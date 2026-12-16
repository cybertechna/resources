#!/usr/bin/env python3
"""Prepare a Substack summary post from a blog post's front matter.

Usage: substack <slug> [--no-open]

Opens a page to copy into Substack, puts the title on the clipboard, shows the hero image in Finder,
and warns if the post is not live on the website yet. Publishes nothing."""
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = "https://cybertechna.com"
REPO = Path(__file__).resolve().parent.parent / "cybertechna.com"
BLOG = REPO / "astro/src/content/blog"
RESOURCES = REPO / "astro/src/content/resources"


def load(slug):
    """The post's text: the file on disk, else the copy on origin/main."""
    path = BLOG / f"{slug}.md"
    if path.exists():
        return path.read_text()
    shown = subprocess.run(["git", "-C", str(REPO), "show", f"origin/main:astro/src/content/blog/{slug}.md"],
                           capture_output=True, text=True)
    if shown.returncode:
        names = "\n  ".join(sorted(p.stem for p in BLOG.glob("*.md")))
        sys.exit(f"No post called '{slug}'. Posts:\n  {names}")
    return shown.stdout


def front_matter(text):
    """The simple YAML our posts use: `key: value`, quoted values and `key: |` blocks. No PyYAML needed."""
    meta, key, block = {}, None, []
    for line in text.strip("\n").split("\n") + ["end:"]:
        if key and (line.startswith("  ") or not line.strip()):
            block.append(line[2:])
            continue
        if key:
            meta[key], key, block = "\n".join(block).strip(), None, []
        m = re.match(r"([A-Za-z_]\w*):\s*(.*)$", line)
        if not m:
            continue
        name, value = m.group(1), m.group(2).strip()
        if value in ("|", ">"):
            key = name
        elif len(value) > 1 and value[0] == value[-1] == '"':
            meta[name] = json.loads(value)
        elif len(value) > 1 and value[0] == value[-1] == "'":
            meta[name] = value[1:-1].replace("''", "'")
        else:
            meta[name] = value
    return meta


def inline(md):
    """Escape text and turn [label](url) into links."""
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', html.escape(md, quote=False))


def is_live(url):
    got = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "10", url],
                         capture_output=True, text=True)
    return got.stdout == "200"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if len(args) != 1:
        sys.exit(__doc__)
    slug = args[0].removesuffix(".md").split("/")[-1]
    do_open = "--no-open" not in sys.argv

    _, front, body = load(slug).split("---", 2)
    meta = front_matter(front)
    teaser = (meta.get("substackTeaser") or "").strip()
    if not teaser:
        sys.exit(f"'{slug}' has no substackTeaser in its front matter. Add one and run this again.")
    title, url = meta["title"], f"{SITE}/blog/{slug}"

    parts = [f"<p>{inline(p)}</p>" for p in teaser.split("\n\n")]
    parts.append(f'<p><a href="{url}">Read the full post: {html.escape(title)}</a></p>')
    for rid in dict.fromkeys(re.findall(r"\]\((?:https://cybertechna\.com)?/resources/([a-z0-9-]+)\)", body)):
        entry = RESOURCES / f"{rid}.json"
        name = json.loads(entry.read_text()).get("title") if entry.exists() else None
        name = name or rid.replace("-", " ").title()
        parts.append(f'<p>Go further: <a href="{SITE}/resources/{rid}">{html.escape(name)}</a></p>')

    tags = ", ".join(t.strip().strip("\"'") for t in (meta.get("tags") or "").strip("[]").split(",") if t.strip())
    if tags:
        parts.append(f"<hr><p><small>Tags (not part of the post):</small><br>{html.escape(tags)}</p>")

    page = Path(tempfile.gettempdir()) / f"substack-{slug}.html"
    page.write_text('<!doctype html><meta charset="utf-8"><title>Substack: ' + html.escape(title) + "</title>"
                    '<body style="max-width:640px;margin:40px auto;font:18px/1.6 Georgia,serif">' + "".join(parts))

    hero = (BLOG / meta["heroImage"]).resolve() if meta.get("heroImage") else None
    caption = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", meta.get("heroCaption") or "")

    print(f"\nTitle     {title}   (on your clipboard)")
    print(f"Subtitle  {meta.get('description', '')}")
    print(f"Date      {meta['pubDate']}")
    print(f"Image     {hero if hero else 'none'}")
    print(f"Caption   {caption or 'none'}")
    print(f"Button    Read the full post -> {url}")
    print(f"Tags      {tags or 'none'}")
    print(f"Page      {page}")
    if not is_live(url):
        print(f"\nWARNING: {url} is not live. Deploy the website before you send this.")
    if do_open:
        subprocess.run(["pbcopy"], input=title, text=True)
        subprocess.run(["open", str(page)])
        if hero and hero.exists():
            subprocess.run(["open", "-R", str(hero)])


if __name__ == "__main__":
    main()
