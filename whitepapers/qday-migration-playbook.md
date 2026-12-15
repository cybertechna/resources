---
title: "Q-Day Migration Playbook"
subtitle: "Five working steps for the person who has to act on post-quantum cryptography"
header: "Deep Dive"
category: "Q-Day Migration Playbook"
series: "The Techna Maneuver | Deep Dive"
preparedby: "Kevin Robinson, Cybertechna LLC"
author: "Kevin Robinson"
date: "December 2026"
audience: "Security leads, infrastructure owners, and vendor-risk managers"
toc: true
toc-depth: 1
numbersections: false
topcolor: charcoal
bottomcolor: darkgrey
backpage-title: "Start the migration before the machine exists"
backpage-text: "Cybertechna helps organizations build a cryptographic inventory, rank their exposure, and turn a migration into a plan with an owner, an order, and a budget. If you want help applying this playbook, get in touch."
# Website entry (read by publish-resource.py; pandoc ignores it)
resource:
  id: 9c06ab15-e6dc-4a16-a576-94cd57c5409d
  slug: qday-migration-playbook
  kind: Guide
  title: "Q-Day Migration Playbook: Five working steps for the person who has to act on post-quantum cryptography"
  card-title: "Q-Day Migration Playbook"
  summary: "Five working steps to find where your keys are exchanged, rank your data, ask your vendors, migrate in order, and rehearse an algorithm swap before you have to."
  cta: "Get the playbook"
  order: 5
  landing: true
---

# Executive summary

**Your encryption is not broken. The way it starts is the part that needs a plan.**

A large quantum computer, if one is built, would break the public-key cryptography that sets up your encryption keys and signs your certificates. AES, which encrypts the data itself, is not the weak point. An attacker can record encrypted traffic today and decrypt it later, so data that must stay secret for years is exposed before any such machine exists. Government timelines run from 2028 to 2035, and a migration takes years.

This playbook turns that into five working steps: find where your keys are exchanged, rank your data by how long it must stay secret, ask your vendors the same questions, migrate in a sensible order, and rehearse swapping an algorithm before you have to. Each step ends in something you can hand to a colleague: an inventory, a ranked list, a vendor tracker, a sequence, and a measured time.

It is the practical companion to Cybertechna's [Q-Day post](https://cybertechna.com/blog/qday-separating-fact-from-hype). The post separates fact from hype. The playbook is for the person who has to act on it.

# What is inside

| Step | What you do | What you end with |
|:-----|:------------|:------------------|
| 1. Find | Locate every place keys are exchanged or checked: web endpoints, VPNs, SSH, certificate authorities, code and firmware signing, devices | A cryptographic inventory |
| 2. Rank | Sort systems by how long their data must stay secret and whether an attacker can record it | A ranked list in four tiers |
| 3. Ask | Send every vendor the same questions on hybrid key exchange, signatures, libraries, and upgrade paths | A vendor tracker with dates |
| 4. Order | Migrate in waves, starting with the edges you control and the data most exposed to recording | A sequence you can budget |
| 5. Rehearse | Run a drill that swaps an algorithm on one system and time it | A measured baseline |

The playbook closes with a list of sources and notes on what to verify, then two appendices: a one-page worksheet with a 90-day checklist (Appendix A) and a blank vendor tracker (Appendix B).

## Who it is for

Security leads, infrastructure and platform owners, and the people who manage vendor risk, along with the executives who sponsor their work. You do not need to be a cryptographer.

After working through it, you can:

- Say where your organization uses public-key cryptography, and which uses a quantum computer would break.
- Name the data that has to stay secret the longest, and show where it crosses networks an attacker could record.
- Send vendors a consistent set of questions and track their answers.
- Put an owner, an order, and a budget against the migration.
- Tell your leadership how long an algorithm change takes, from a drill and not from a guess.

It is a working guide, not a compliance certification or legal advice. The tiers, waves, questions, and drill are Cybertechna's suggestions, so your mileage may vary: use them as a starting point of your own and adjust them to your environment. Confirm dates and standards against the primary texts before you cite them in a contract.

# Step 1: Find every place keys are exchanged

The output of this step is a cryptographic inventory: one row for every place your organization agrees on a key, signs something, or checks a certificate. It is the longest step, and every later step depends on it.

The guidance agrees on what the inventory is for and differs on how formal it should be. The UK's National Cyber Security Centre says the discovery exercise ["is not intended to be a formal asset register"](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines); it wants an understanding of each system's nature, scale, version and patch level where available, and dependencies. The U.S. Office of Management and Budget's memo [M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) tells federal agencies to use automation for inventory where feasible and recommends a central cryptographic bill of materials (CBOM) fed by automated tools. Start with what you can find in weeks, then deepen it.

**Where to look.** The first column is where keys are agreed or checked. The other two columns are Cybertechna's practical suggestions, not taken from a standard, so use them as a starting point of your own.

| Where | What to record | How to find it |
|:------|:---------------|:---------------|
| Public web and API endpoints | Key exchange groups offered, certificate algorithm and key size, TLS library and version | Scan your external addresses; check load balancer and CDN settings |
| Internal services and service mesh | Same, plus who owns the service | Configuration review; ask platform teams |
| VPNs and remote access | Key exchange and signature algorithms, gateway vendor and version | Gateway configuration and vendor documentation |
| SSH and file transfer | Key types and key exchange algorithms in use | Server configuration; key inventories |
| Certificate authorities and certificate management | Algorithms in the root and issuing certificates; certificate lifetimes | Export from your CA or certificate manager |
| Code, firmware, and document signing | Signature algorithm, who holds the key, how long the key lives | Build pipeline settings; hardware security module (HSM) records |
| Email and identity | S/MIME, SAML and token signing, Wi-Fi authentication | Identity provider and mail gateway configuration |
| Embedded devices and operational technology | Whether the algorithm can be changed at all | Vendor documentation; device configuration |
| SaaS and vendor products | Which of your data crosses them and how it is protected | Step 3 |

**What to record for each row.** Keep it short: the system, its owner, the protocol, the key exchange algorithm, the signature or certificate algorithm and key size, the library and version, who controls the configuration (you or a vendor), and the data it protects. Step 2 adds the data's lifetime.

Three rules keep the inventory honest:

- **Flag what the quantum threat breaks.** The OWASP CycloneDX guide to CBOMs [names RSA, DH, ECDH, DSA, and ECDSA](https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-CBOM-en.pdf) as not quantum-safe, so these are the rows to mark. Also mark any 1024-bit RSA keys, which the Q-Day post covers as a separate, classical risk.
- **A library that supports an algorithm is not proof that it is used.** The same guide separates what a component provides from what a system depends on. Record what each system negotiates, not only what its library could do.
- **Mark what cannot change.** Under OMB's memo, systems that cannot support post-quantum or hybrid cryptography ["must be identified and given priority for replacement or decommissioning."](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) A private organization can borrow the habit.

If you want a standard format, the CycloneDX CBOM records algorithms, certificates, protocols, and keys, with fields for classical and quantum security levels. A spreadsheet with the columns above is enough to start. NIST's National Cybersecurity Center of Excellence runs a [migration project](https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc) with a discovery workstream, and its practice guide was still marked "Preparing Draft" when this playbook was written.

# Step 2: Rank systems by how long the data must stay secret

The output of this step is a ranked list. Not every row in the inventory is equally urgent, and the ranking comes from three questions about the data each system protects.

1. **How long must it stay secret?** Count from today, not from when it was created.
2. **Can an attacker record it?** Data that crosses the internet, a partner link, or a cloud interconnect can be captured in transit. Data that never leaves a tightly controlled segment is a harder target.
3. **Can it be re-secured later?** A password can be changed. A merger file, a medical record, or a design cannot be made secret again once it has been decrypted.

The logic is the model from the Q-Day post, often credited to Michele Mosca. Add the years the data must stay secret to the years your migration will take. If the total exceeds the years until a capable quantum computer exists, you have a problem today. Nobody knows the third number, so the planning habit is to work with the first two. The post's example: records that must stay confidential for 20 years, with an 8-year migration, are safe only if the machine is more than 28 years away.

**A worked example: the retention gap.** Take a client record that a law or contract says you must keep for seven years, and that the client expects you to keep private for much longer, up to a lifetime. The retention rule sets how long you hold the record. It does not set how long the record must stay secret, so rank it by the longer of the two. Now think about the copy an attacker could hold. If the record crosses a network today under classical key exchange, a recording of it stays readable for as long as the capable machine takes to arrive, and that copy does not expire when your seven years do. Hybrid key exchange cannot protect what was already recorded. It stops the pile from growing, which is why Step 4 moves key exchange first. The numbers here are an illustration, not legal advice: retention periods and privacy duties vary by law and contract, so write down which one governs each class of data.

The same logic explains why the recording attack applies to key exchange and not to signatures. A signature has to be forged at the moment it is checked, so a recording made today gives the attacker nothing to forge later.

Once each row has an answer, sort the list into tiers. The tier definitions are Cybertechna's suggestion, built on the key-exchange-before-signatures ordering in the Q-Day post. Your mileage may vary, so adjust them to your own data and risk.

| Tier | What is in it | Why it ranks here |
|:-----|:--------------|:------------------|
| A | Long-lived confidential data crossing untrusted networks: health and financial records, merger files, source code, contracts, long-term backups in transit | The harvesting target: recorded now, readable later, and it cannot be re-secured |
| B | Long-lived signing keys: firmware roots, code-signing keys, internal CA roots | A forgery needs a capable machine at the time of signing, but the keys and the devices that trust them last for years |
| C | Long-lived data on links you tightly control | Lower exposure, but the data still ages badly |
| D | Short-lived data and ordinary session traffic | Little value to a future decryptor, and the cheapest to fix because edge settings cover most of it |

The U.S. government used a similar approach for its own systems. OMB's [M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) tells agencies to prioritize high-impact systems and high value assets, along with other systems that hold highly sensitive data or are particularly vulnerable to quantum attack. It also names systems that use the listed algorithms for logical access control, and data expected to stay mission-sensitive in 2030.

Two things to watch:

- **Rank the data, not the server.** One server can hold a Tier A archive and a Tier D cache. Record both, and migrate to the higher tier.
- **Write the lifetime down, with a reason.** "Seven years because of the retention rule" can be defended later. "Long" cannot.

# Step 3: Ask your vendors the right questions

The output of this step is a vendor tracker. Your timeline is bounded by your slowest critical vendor, and a vendor you have not asked cannot be planned around.

Three sources point the same way:

- The UK NCSC's [timeline guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) tells organizations to "communicate your needs to your suppliers" as part of planning by 2028, and suggests a public statement of intent to signal demand. It also says that if you rely on managed service providers, it is important to ensure that they are doing their own assessment.
- OMB's [M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) tells agencies to reference CISA's list of product categories that use post-quantum standards and to require post-quantum integration in relevant product requirements. It also tells them to define responsibilities with cloud providers under the shared responsibility model.
- CISA's [product category list](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards), [announced on 23 January 2026](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/405c246), focuses on products that are widely used or transitioning. [Infosecurity Magazine's report](https://www.infosecurity-magazine.com/news/cisa-post-quantum-cryptography/) puts cloud platforms and infrastructure, web browsers, messaging software, and endpoint tools such as full-disk encryption among those with support available, and networking hardware, identity and access management, and enterprise security software among those still transitioning. It also reports that CISA said organizations should acquire only post-quantum-capable products in the listed categories when planning future procurements. The category names here come from that press report, so check them against CISA's list. CISA also publishes a resource titled "Post-Quantum Questions to Ask Your Vendors," which is worth comparing with the question set below.

That gives a rough guide to who will answer quickly. Cloud and browser vendors are furthest along. Network equipment, identity systems, and security software are the likely laggards, and they sit in the middle of your environment.

**The question set.** Send the same questions to every vendor whose product touches Tier A or Tier B data. These are Cybertechna's questions, shaped by the sources above. Add and drop questions to suit your vendors.

| Area | Ask |
|:-----|:----|
| Exposure | Which of our data and connections pass through this product, and which algorithms protect each one for key exchange and for signatures? |
| Key exchange | Do you support hybrid key exchange today, such as the TLS group X25519MLKEM768 defined in [RFC 10024](https://datatracker.ietf.org/doc/html/rfc10024), or ML-KEM on its own? In which version, and is it on by default? |
| Signatures | What is your plan for ML-DSA or SLH-DSA in certificates, code signing, and firmware signing, and by what date? |
| Libraries | Which cryptographic libraries and versions does the product ship? Cloudflare's [support list](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/index.md) says OpenSSL 3.5.0 and later enables hybrid key exchange by default, so the library version is a quick first check. |
| Validation | Which cryptographic modules are validated under FIPS 140-3, and does validation cover the post-quantum algorithms? |
| Changing algorithms | Is an algorithm change a configuration setting, a software update, or a hardware replacement? |
| Evidence | Can you give us a cryptographic or software bill of materials that lists the algorithms in the product? |
| Fallback | If a new algorithm is found weak, as HAWK was in July 2026, how fast can you ship a replacement? |
| Cost and timing | What does the upgrade cost, what downtime does it need, and is it covered by our current contract? |

**What to do with the answers.** Record each one in a tracker with a response date and a risk rating. A blank template is in Appendix B. "Change type" in the template is configuration, update, or replacement. Three habits matter more than the format. Put a date on every answer, since "on the roadmap" decays. Treat a non-answer as an answer, and rate the vendor accordingly. Add the questions to vendor reviews and contract renewals so the next review asks them without being reminded. Have counsel look at any contract wording before you send it.

# Step 4: Choose a migration order by system

The output of this step is a sequence you can put a budget against. The order follows two ideas from the Q-Day post: key exchange moves first because it protects against harvesting, and signatures can follow because a forgery needs a capable machine at the moment of signing. The waves below are Cybertechna's suggestion, built on those ideas and on the milestones that governments have published. Your mileage may vary, so use them as a starting point of your own.

1. **Wave 0, now: ownership and visibility.** Name an owner and a budget line, finish the inventory (Step 1), rank the data (Step 2), and send the vendor questions (Step 3). None of this changes a production system.
2. **Wave 1: edges you control.** Update libraries and turn on hybrid key exchange at CDNs, load balancers, reverse proxies, and VPN gateways, then test that the hybrid group is negotiated. Cloudflare's [support list](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/index.md) names `X25519MLKEM768` as the TLS hybrid group and says current Chrome, Edge, Firefox, and Safari offer it by default, so the client side is largely covered. Check the server side yourself, using the test below.
3. **Wave 2: Tier A data in transit.** Site-to-site VPNs, partner and supplier links, cloud interconnects, and backup replication that carry long-lived confidential data. These are the links an attacker would record.
4. **Wave 3: internal services.** Service-to-service traffic, databases, and internal APIs, in the order of the ranking from Step 2.
5. **Wave 4: signatures and roots.** Code signing, firmware signing, and internal certificate authorities. Start the design early, because replacing a root or a firmware key is slow, but expect the cutover to come after key exchange.
6. **Wave 5: what cannot change.** Embedded devices, operational technology, and vendor products without an upgrade path. Decide whether each is replaced, isolated, or retired, and put the replacement date in the budget.

The diagram shows the same six waves in order. Blue boxes move key exchange, the amber box moves signatures, and the dashed box holds what cannot be upgraded and needs an early decision.

```mermaid
flowchart TB
    subgraph R1[" "]
        direction LR
        W0["<b>Wave 0 · now</b><br/>Owner, inventory,<br/>ranking, vendor questions<br/><i>visibility</i>"]
        W1["<b>Wave 1</b><br/>Edges you control:<br/>hybrid key exchange<br/>on and tested<br/><i>key exchange</i>"]
        W2["<b>Wave 2</b><br/>Tier A data in transit:<br/>VPNs, partner links,<br/>backups<br/><i>key exchange</i>"]
        W0 --> W1 --> W2
    end
    subgraph R2[" "]
        direction LR
        W3["<b>Wave 3</b><br/>Internal services,<br/>in ranked order<br/><i>key exchange</i>"]
        W4["<b>Wave 4</b><br/>Roots and signing keys:<br/>code, firmware,<br/>internal CAs<br/><i>signatures</i>"]
        W5["<b>Wave 5</b><br/>What cannot change:<br/>replace, isolate<br/>or retire<br/><i>decide early</i>"]
        W3 --> W4 --> W5
    end
    R1 --> R2
    style R1 fill:#f3f6fa,stroke:#c5d0dc,stroke-width:1.5px
    style R2 fill:#f3f6fa,stroke:#c5d0dc,stroke-width:1.5px
    classDef now fill:#ffffff,stroke:#1f3a5f,stroke-width:2px,color:#1f2933
    classDef kex fill:#e8f1fb,stroke:#1f3a5f,stroke-width:2px,color:#1f2933
    classDef sig fill:#fdf1e3,stroke:#b4691f,stroke-width:2px,color:#1f2933
    classDef fix fill:#f3f4f6,stroke:#5b6b7c,stroke-width:2px,stroke-dasharray: 5 4,color:#1f2933
    class W0 now
    class W1,W2,W3 kex
    class W4 sig
    class W5 fix
```

**A quick server-side test.** From a machine with OpenSSL 3.5 or later, offer only the hybrid group:

```
openssl s_client -connect example.com:443 -groups X25519MLKEM768
```

The `-groups` option is documented in the [OpenSSL s_client manual](https://docs.openssl.org/3.5/man1/openssl-s_client/), and RFC 10024 names the group. If the handshake completes, the server accepted the hybrid group. If it fails with a handshake error, the server does not offer it. Replace `example.com` with your own host, and run the test from a lab machine first.

The governments' milestones give you outer limits to plan inside.

| Source | Milestone |
|:-------|:----------|
| [UK NCSC](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), published 20 March 2025 | By 2028, finish discovery and assessment and draft a plan. By 2031, finish the highest-priority migration. By 2035, finish. |
| [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf), 24 June 2026, for federal agencies | Inventory and strategy in 2026 to 2027. Key establishment for priority systems in 2028 to 2030. Digital signatures for priority systems in 2031. Everything remaining by 2035. |

Two cautions on using these dates. They are government deadlines for government systems, and the NCSC and OMB documents say nothing binding about your private systems, though the Q-Day post covers the contractor rule that may reach you. And a date is a ceiling: Tier A data is exposed to recording today, so it should not wait for the ceiling.

Write the order down as a table with a quarter, an owner, and a budget for each wave. If a wave has no owner, it will not happen.

# Step 5: Rehearse the swap

The output of this step is a number: how long it takes your organization to replace an algorithm, measured in a drill and not guessed. The Q-Day post asks whether you could replace an algorithm in a single budget cycle and whether you have ever rehearsed it. This step answers both.

The skill being tested has a name. NIST's paper on crypto agility, [CSWP 39](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final), defines it as "the capabilities needed to replace and adapt cryptographic algorithms in protocols, applications, software, hardware, firmware, and infrastructures while preserving security and ongoing operations." The final version is dated 29 June 2026. The exercise below is Cybertechna's design, not NIST's method, so adapt it to your own organization.

The case for rehearsing is recent. The Q-Day post records that an attack found with Claude, whose maker Anthropic published the result, ended the HAWK signature candidate within a day of disclosure in July 2026, and that an ordinary classical attack broke the SIKE candidate in 2022. Neither algorithm was in your systems, but the next one to fail might be.

**The drill.** Run it as a tabletop first, then repeat it on one real system.

1. **Pick the scenario.** "A respected group reports a practical weakness in an algorithm we use for key exchange. Vendors say patches will take weeks. We want to move to a different algorithm."
2. **Pick the system.** Choose one Tier D or Tier C system with a willing owner, so a mistake costs little.
3. **Start the clock and ask the first question.** "Where do we use this algorithm?" Answer it from the inventory and write down how long it took.
4. **Walk the change.** Who approves it, what must be tested, which vendors must act, what the rollback is, and who communicates with customers.
5. **Do it for real on the chosen system**, in a test environment first, and time each stage.
6. **Record the gaps.** Every place the drill stalled is a finding: a missing owner, an unknown dependency, a hard-coded algorithm, a certificate that cannot be reissued quickly.

**What to measure.** Write your own numbers down. The goal is a baseline you can improve at the next drill, not a target taken from someone else.

| Measure | Why it matters |
|:--------|:---------------|
| Time to list every use of the algorithm | Shows whether the inventory is usable under pressure |
| Time to decide who may approve the change | Shows whether authority is settled in advance |
| Time to change and test one system | The unit cost of a migration |
| Number of systems that need a vendor | Shows how much of the timeline you do not control |
| Number of hard-coded algorithms found | The direct measure of crypto agility |
| Time to roll back | Whether you can try a change safely |

Repeat the drill at least once a year, and after any large change to the environment. The Q-Day plan already calls for an annual review, and the drill result is its most useful input.

# Sources and what to verify

*As of 10 December 2026.*

Pages used:

- [UK NCSC, Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), published 20 March 2025.
- [OMB Memorandum M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf), 24 June 2026.
- [IETF RFC 10024, Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3](https://datatracker.ietf.org/doc/html/rfc10024), August 2026, a Proposed Standard that names the hybrid groups.
- [OpenSSL s_client manual](https://docs.openssl.org/3.5/man1/openssl-s_client/), for the `-groups` option.
- [NIST CSWP 39, Considerations for Achieving Crypto Agility](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final), final update 29 June 2026.
- [NCCoE, Migration to Post-Quantum Cryptography](https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc), a project overview.
- [OWASP CycloneDX guide to CBOM](https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-CBOM-en.pdf).
- [Cloudflare, post-quantum support](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/index.md), a vendor page whose version numbers change often.
- [CISA, Product Categories for Technologies That Use Post-Quantum Cryptography Standards](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards).
- [CISA bulletin on product categories](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/405c246), 23 January 2026, and [Infosecurity Magazine's report on it](https://www.infosecurity-magazine.com/news/cisa-post-quantum-cryptography/).

Before you rely on this:

- **CISA's category list.** The category names and buying advice come from press coverage of the list, and the CISA bulletin itself does not repeat them. Check them against [CISA's page](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards), which could not be opened while this playbook was written.
- **The OpenSSL test.** The command is built from the documented `-groups` option and the group name in RFC 10024, and the manual does not describe what the output looks like. Try it on a host you own, and also on a host you know supports the hybrid group, before you depend on it.
- **OMB M-26-15.** It applies to federal agencies and excludes national security systems. It is used here as a template to borrow from, and it does not bind a private company.
- **Version numbers.** The library and browser versions come from Cloudflare's page. Confirm them against each project.
- **Cybertechna's own material.** The tiers, the waves, the question set, the tracker columns, the drill, and its measures are suggestions built on the sources above and the Q-Day post. They are not from a standard. Your mileage may vary, so use them as a starting point of your own.
- **Dates in the Q-Day post.** The CNSA 2.0, EU, and IR 8547 dates there come from secondary summaries. Confirm them against the publications before you cite them.

# Appendix A: One-page worksheet

Fill this in once, date it, and review it every year. Each line is the output of one step.

| Line | Your answer |
|:-----|:------------|
| Owner and budget line for cryptographic migration | &nbsp; |
| Inventory: systems covered, and systems not yet covered | &nbsp; |
| Rows flagged as RSA, Diffie-Hellman, or elliptic-curve | &nbsp; |
| Any 1024-bit RSA keys found | &nbsp; |
| Tier A data: what it is, where it crosses untrusted networks, how long it must stay secret | &nbsp; |
| Vendors asked, vendors answered, vendors with no answer (tracker in Appendix B) | &nbsp; |
| Edges with hybrid key exchange turned on and tested | &nbsp; |
| Systems that cannot change, with replace, isolate, or retire decision | &nbsp; |
| Wave schedule: quarter, owner, and budget for each wave | &nbsp; |
| Last rehearsal: date, scenario, time to list every use, gaps found | &nbsp; |
| Next review date | &nbsp; |

## A checklist for the first 90 days

- [ ] Name the owner and set the budget line.
- [ ] Choose the inventory method and the template.
- [ ] Inventory public endpoints and VPNs first.
- [ ] Write down the lifetime of each class of data, with the reason.
- [ ] Send the vendor questions to every vendor that touches Tier A or Tier B data.
- [ ] Turn on hybrid key exchange at one edge and confirm it negotiates.
- [ ] Run the first tabletop drill and record the baseline.
- [ ] Book the annual review.

# Appendix B: Vendor tracker template

Copy this into a spreadsheet, send the question set from Step 3 to each vendor that touches Tier A or Tier B data, and record each answer with a date. "Change type" is configuration, update, or replacement. Your mileage may vary, so add the columns your vendor reviews need.

| Vendor and product | Tier | Asked on | Hybrid key exchange | Signature plan | Change type | Risk |
|:-------------------|:-----|:---------|:--------------------|:---------------|:------------|:-----|
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |