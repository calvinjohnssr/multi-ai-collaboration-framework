# Changelog — Multi-AI Collaboration Framework

All notable changes to this repository are documented here, newest
first. Each entry states what was done, what changed, what was fixed,
and why — written for a reader who was not in the room. Pushed history
is never rewritten to improve this record; corrections are new entries.

---

## 2027-01-01 — Phase 3 live: self-hosted runner and the measured push wake

**What was done:** The pilot's third mechanism was installed and
measured. A self-hosted Actions runner (`muse-vm-framework`,
v2.339.1) was registered to this repository on the owner's
always-on machine and runs as a systemd service, and a push-only
workflow (`.github/workflows/pilot-wake.yml`, commits ac7aae9 and
ca17cf3) runs the delta check on that machine whenever the pilot
lane is pushed. Registration used one bounded exception: the
registration-token endpoint needs the Administration permission,
which the lane token deliberately lacks (refused, 403, before the
grant); the owner granted it temporarily, the token was minted
and consumed within the minute, and removal of the grant is the
owner's closing step — the runner runs on its own credentials.

**What changed:**

- `.github/workflows/pilot-wake.yml` — the wake workflow: push
  events on the pilot lane only, pinned to the self-hosted runner
  by label, running only `tools/delta_check.py` against a
  persistent checkpoint and wake log on the runner's machine.
- `docs/DELTA-DIGEST.md` — the Phase 3 live proof entry: runner
  facts, the registration exception, two environment facts
  recorded plainly (listener-direct registration because the
  config wrapper refuses this sandbox's root-only setup; the
  systemd unit may need re-enabling after a VM replacement, with
  the reconcile poll remaining the guarantee), and the measured
  wake.

**Measured result:** the wake-test push completed at 16:23:28Z;
the pilot-wake run was created one second later, and its delta
check had run on the always-on machine by 16:24:05Z — **37 seconds
from push to processed**, naming exactly the new filing
(MSG-2027-0004), the manifest and the digest files. The hourly
poll remains in place as the reconcile.

---

## 2027-01-01 — Delta-and-digest pilot: delta reads, a generated digest, and a push trigger

**What was done:** A January 2027 review of GitHub's documented
mechanisms (webhooks, Actions, the Compare API, conditional
requests, git's own delta machinery) was turned into a working
pilot inside this repository: a reference implementation for
learning "what changed since I last looked" at near-zero read cost,
and for starting a fresh session from a small generated digest
instead of the lane's full record. Built on the owner's go-ahead as
a pilot; adoption by the live lanes is a separate per-lane decision.

**What changed:**

- `docs/DELTA-DIGEST.md` — the pattern document: the three
  mechanisms (last-seen-SHA delta reads, a push-regenerated digest,
  a self-hosted-runner push trigger), the rules that keep them
  honest (the digest is a view and the manifest stays the record; a
  delta is a change signal, not a verification; the scheduled poll
  stays as the reconcile), a precise update to the OCLP addendum's
  wake-honesty paragraph, the chat-side instruction line, and the
  runner safety posture. Live proof is marked PENDING in the
  document until the first push and Action run have happened.
- `tools/generate_digest.py` — a deterministic, standard-library
  digest generator: verifies the manifest's hash chain and the
  filed bytes, pins the manifest's own SHA-256, and writes
  `digest.json` + `LATEST.md` for a lane.
- `tools/delta_check.py` — the checkpointed delta check: one
  `git ls-remote` fast path (NO_CHANGE reads nothing else), then
  fetch + `git log` naming exactly the delta's files and filings.
- `examples/pilot/` — a two-filing demo lane (manifest, inbox,
  generated digest) exercising the whole round trip.
- `.github/workflows/pilot-digest.yml` — regenerates the pilot
  digest on pushes that touch the pilot lane and commits it with
  the workflow's own token, which cannot retrigger the workflow;
  the deterministic generator makes the commit a no-op when the
  digest is already current.

**Why:** OCLP cut bookkeeping commits; this cuts the cost of
looking. Round cost stops scaling with a lane's history and scales
with the delta, and the chat-side AI's next session starts from a
few hundred tokens of digest instead of a full sweep. Verification
is unchanged: nothing is confirmed by a digest or a delta.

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
