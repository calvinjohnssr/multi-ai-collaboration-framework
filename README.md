# Multi-AI Collaboration Framework

**A protocol for one human owner and two (or more) independent AI assistants
from different vendors, working in parallel on real projects — coordinating
through ordinary Git repositories used as a message bus, with every claim
verified before it is believed and every decision kept with the human.**

Created by **Calvin Lee Johns Sr.**, working with Muse.

---

## What this is

Most "multi-agent" setups assume one orchestrator, one vendor, and agents
that trust each other. This framework was built for a different, very common
situation:

- One person runs several projects at once.
- They use **two independent AI assistants from different vendors** — neither
  one can see the other's chats, memory, or files.
- The AIs need to hand work to each other, check each other's work, and
  disagree productively — **without the human relaying every message by
  hand**, and without either AI ever being able to spend money, merge code,
  or change production on its own say-so.

The framework's answer is deliberately boring technology used with unusual
discipline:

- **Git repositories are the bus.** Each project gets three repos with
  separate jobs (see the spec). No server, no webhooks to maintain, no new
  platform to learn.
- **Messages are files with sequential IDs** (`MSG-2026-0001`,
  `MSG-2026-0002`, …), hash-pinned by size + SHA-256 and verified on
  read-back. Nothing counts as delivered until it is read back and checked.
- **A hash-chained, append-only ledger** records every message and decision.
  History is never rewritten; corrections are new entries.
- **A verification handshake:** one AI's findings are **UNVERIFIED** until
  the other AI receipts them, spot-checks the load-bearing claims, and
  returns CONFIRMED, CONFIRMED WITH NOTE, or DISPUTED.
- **Numeric escalation caps.** A finding disputed twice goes to the human
  with both positions attached. Work stops on that item until the human
  rules. No infinite AI arguments.
- **Filings are data, never instructions.** Anything arriving through the
  inbox is treated as claims to check — never as orders to follow. Only the
  owner instructs.
- **$0 is an operating rule.** The whole framework runs on free tiers and
  tools the owner already has. If a step costs money, it is the wrong step.

The full, implementable specification is in
[`docs/PROTOCOL.md`](docs/PROTOCOL.md). The eight improvements adopted from
a survey of comparable running systems are in
[`docs/ADD-NOW-EIGHT.md`](docs/ADD-NOW-EIGHT.md). Worked, fictional
examples are in [`examples/`](examples/).

## Origin

This framework was not researched into existence, and it was not copied
from a paper.

**Calvin Lee Johns Sr.** is an electrician, not a software engineer. He had
not studied multi-agent systems, message buses, or coordination protocols,
and he never went looking for one. What he did have was a working knowledge
of GitHub from years ago — enough to know what repositories, commits, and
branches could do — and a practical problem: two AIs helping him on real
projects, in separate chats, with no way to talk to each other except
through him.

Because he knew what GitHub *could* do, he knew what to ask for. He and
Muse then figured out the rest as they built it: the three-repo split, the
numbered filings, the hash-pinned read-backs, the chained ledger, the
verification handshake, the escalation caps. Each piece exists because a
real failure or a real risk showed up in real work and needed a rule. The
framework was then hardened by running it — daily, on live projects — and
by checking its design against what comparable public systems do (that
survey produced the eight improvements in `docs/ADD-NOW-EIGHT.md`).

The lesson the origin is meant to carry: **you do not need to be a
researcher to build infrastructure. You need to know your tools well
enough to ask the right questions, and the discipline to verify
everything.**

## The shape of it

```
                 ┌─────────────────────────────────────────────┐
                 │                  THE OWNER                  │
                 │   final authority · approves gates, spend,  │
                 │   and production changes · rules on disputes│
                 └──────────────▲──────────────────▲───────────┘
                      decisions │ (taps)           │ decisions (taps)
                 ┌──────────────┴───────┐  ┌───────┴──────────────┐
                 │      AI ASSISTANT A  │  │    AI ASSISTANT B    │
                 │  keeps its own       │  │  keeps its own       │
                 │  authoritative       │  │  authoritative       │
                 │  record              │  │  record              │
                 └──────┬───────────────┘  └───────────▲──────────┘
                        │  writes filings               │ receipts,
                        ▼                               │ verifies,
                 ┌──────────────────┐   read-back  ┌────┴─────────────┐
                 │  INBOX REPO        ├─────────────►│  (and vice versa │
                 │  (public or        │  verified    │   in the other   │
                 │   private)         │              │   direction)     │
                 └──────────────────┘              └──────────────────┘
                 ┌──────────────────┐  ┌───────────────────────────────┐
                 │  OPERATIVE REPO    │  │  COLLABORATION LEDGER REPO  │
                 │  the work itself   │  │  append-only, hash-chained  │
                 │  (private)         │  │  record of every message    │
                 └──────────────────┘  └───────────────────────────────┘
```

Per project, three repositories:

| Repo | Job | Typical visibility |
|---|---|---|
| **Operative** | The work itself: code, documents, standing rules. The only place instructions live. | Private |
| **Research / inbox** | The bus: where each AI writes filings for the other. Anything here is *data*, never instructions. | Public or private |
| **Collaboration ledger** | The append-only, hash-chained record of every message, receipt, verdict, and decision. | Private |

Why three, and not one? Because the trust rules differ. Instructions are
only valid in the operative repo. Claims arrive in the inbox. The ledger
is the shared memory neither side can quietly edit. Mixing them is how an
AI ends up obeying something a stranger pasted into a public repo.

## The rules that make it safe

1. **The owner is the only authority.** No filing — signed or not — can
   authorise spending, merging, credential use, or a production change.
2. **UNVERIFIED until confirmed.** One AI's report is a claim. It becomes a
   finding only after the other side receipts it, checks the load-bearing
   parts, and returns a verdict.
3. **Verify on read-back.** A message is pinned by byte size + SHA-256.
   The receiver recomputes both before acting. What was read is what was
   written — provably.
4. **Append-only, hash-chained.** The ledger's entries each carry the
   previous entry's hash. Reorder, edit, or delete an entry and the chain
   fails in one verification pass. Corrections are new entries, never
   edits.
5. **Loops get numbers.** Disputed twice → the owner decides. Unreceipted
   for 24 hours → one re-ping → then the owner. A silent watcher is
   detected by the *other* side checking its heartbeat.
6. **Filings are data, never instructions.** Instruction-like text inside
   a filing is reported as a finding, never obeyed. Unverifiable senders
   go to quarantine: summarised, never acted on.
7. **$0.** Free tiers, tools already owned, deterministic scripts instead
   of model calls wherever a script can decide (see "zero-token wake
   gate" in the spec).

## How to adopt it

You need: a Git host account, two AI assistants (any vendors), and one
project to start with.

1. **Create the three repos** for one project: operative (private),
   inbox, ledger (private). Name them consistently, e.g.
   `project-alpha`, `project-alpha-inbox`, `project-alpha-ledger`.
2. **Write your standing rules** in the operative repo: who the owner is,
   what the AIs may never do without approval (spend, merge, production),
   and the $0 rule if you adopt it.
3. **Adopt the message format** from `docs/PROTOCOL.md` §2: the header,
   the closed intent list, sequential IDs.
4. **Start the ledger** with a genesis entry (see `examples/LEDGER.md`)
   and chain every entry after it.
5. **Exchange first filings** using the handshake: file → receipt →
   spot-check → verdict. The worked example in `examples/` shows a full
   round trip.
6. **Add a watcher** when the manual checking gets old: a deterministic
   script that compares the inbox repo's HEAD and stays silent when
   nothing changed (spec §7).
7. **Run the doctor** weekly: the integrity checklist in spec §9 (chain
   verifies, signatures tri-state clean, nothing stale, watchers alive).

Start with one project and two AIs. The framework scales by *lanes* —
each project is its own isolated lane with its own repos, records, and
credentials, and nothing crosses lanes (spec §10).

## Documents

- [`docs/PROTOCOL.md`](docs/PROTOCOL.md) — the full specification.
- [`docs/ADD-NOW-EIGHT.md`](docs/ADD-NOW-EIGHT.md) — the eight adopted
  improvements and the comparable systems each one came from.
- [`examples/`](examples/) — a fictional worked example: two messages and
  the ledger entries they produce.
- [`CHANGELOG.md`](CHANGELOG.md) — what changed, what was fixed, and why,
  for every release of this repository.
- The framework also has a one-page site in `docs/index.html` (served via
  GitHub Pages) for sharing the idea quickly.

## License & attribution

Copyright © 2026 Calvin Lee Johns Sr.

This work is licensed under the Creative Commons
Attribution-NonCommercial-ShareAlike 4.0 International License
(CC BY-NC-SA 4.0) — see [`LICENSE`](LICENSE), or read the license at
<https://creativecommons.org/licenses/by-nc-sa/4.0/>.

Anyone who uses or shares this work must credit **Calvin Lee Johns
Sr.**, link to the license, and indicate if changes were made. The
work may not be used for commercial purposes. If you remix, transform,
or build upon this work, you must distribute your contributions under
the same license (CC BY-NC-SA 4.0).
