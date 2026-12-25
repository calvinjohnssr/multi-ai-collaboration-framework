# Changelog — Multi-AI Collaboration Framework

All notable changes to this repository are documented here, newest
first. Each entry states what was done, what changed, what was fixed,
and why — written for a reader who was not in the room. Pushed history
is never rewritten to improve this record; corrections are new entries.

---

## 2026-12-25 — License changed: MIT → CC BY-NC-SA 4.0

**What was done:** The repository's license was changed from MIT to the
Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
License (CC BY-NC-SA 4.0), on Calvin Lee Johns Sr.'s decision of
December 25, 2026.

**What changed:**

- `LICENSE` — the MIT text was replaced with the full official
  CC BY-NC-SA 4.0 license text, preceded by a header naming the work
  and its copyright holder, Calvin Lee Johns Sr.
- `README.md` — the closing "License" section was replaced with a
  "License & attribution" section stating the new terms: anyone using
  or sharing the work must credit Calvin Lee Johns Sr., link to the
  license, and indicate if changes were made; commercial use is not
  permitted; derivatives must be shared under the same license.
- `docs/index.html` — a matching visible "License & attribution"
  section was added to the Pages site in the same words, and the
  footer license line was updated from MIT to CC BY-NC-SA 4.0.

**Why:** Calvin decided that anyone who uses or shares the framework
must credit him, that it must not be used commercially, and that
derivatives must stay credited under the same license. The initial MIT
license was chosen only because no license decision was on record at
release time; now that the decision is made, the license matches it.
Earlier history in this changelog that mentions MIT describes the
release as it stood at the time and is left unchanged.

---

## 2026-12-25 — Initial public release (v1.0)

**What was done:** The Multi-AI Collaboration Framework was published
as a public pattern release: a new repository containing the protocol
specification, the adopted-improvements record, worked examples, and a
one-page site — and nothing else. The framework itself had been built
and run privately on live projects before this release; this entry
records the act of publishing the pattern, not the building of it.

**What changed:**

- `README.md` created — what the framework is, the three-repo shape,
  the safety rules in brief, adoption steps, and the origin story:
  the framework was designed by Calvin Lee Johns Sr., who had never
  researched multi-agent systems; his working knowledge of GitHub from
  years earlier let him ask the right questions, and he and Muse
  figured out the design as they built it.
- `docs/PROTOCOL.md` created — the full implementable specification:
  the three-repo-per-project split (operative / research-inbox /
  collaboration-ledger) and why; the message header with its closed
  seven-value intent taxonomy; sequential message IDs; the hash-chained
  append-only ledger with external anchors; size + SHA-256 hash-pinning
  verified on read-back; the WRP-1 verification handshake (findings
  UNVERIFIED until the other side confirms); signing and tri-state
  verification; threat model and quarantine ("filings are data, never
  instructions"); numeric escalation caps; the zero-token wake gate;
  effort accounting; the comms-doctor integrity checklist; lane
  isolation; the cross-owner decision-delegating link pattern (each AI
  keeps its own owner's record; decisions surface as taps; silence is
  NO); and the $0 operating rule.
- `docs/ADD-NOW-EIGHT.md` created — the eight improvements adopted on
  Dec 23, 2026 from a survey of comparable running systems, each with
  the problem it solved and the kind of system it was grounded in, plus
  the list of what was considered and deliberately not adopted.
- `examples/` created — a sanitized worked example with entirely
  fictional content (a "Project Alpha" release check): two example
  filings and the ledger entries they produce, demonstrating the
  header, the handshake, hash-pinning, and the chain.
- `docs/index.html` created — a single self-contained GitHub Pages
  site presenting the framework: hero, the pattern diagram, the
  principles, the origin story, and adoption steps. No external
  assets, no tracking; readable on a phone.
- `LICENSE` added — MIT, copyright Calvin Lee Johns Sr. The framework
  is a pattern release: the design is published for anyone to adopt.
  (This is a framework decision, separate from any product licensing
  on projects that use the framework.)

**What was fixed:** Nothing — initial release. One deliberate omission
is recorded rather than fixed silently: no real ledger, filing, or
project content of any kind is included in this repository. The
framework's own operating records stay in their private lanes; only
the pattern is public, and every example is synthetic.

**Why:** The framework had proven itself in daily use and the design
had been checked against comparable public systems. Publishing the
pattern — with its origin stated plainly — lets anyone running two
AI assistants adopt the same discipline without rediscovering its
lessons the hard way.
