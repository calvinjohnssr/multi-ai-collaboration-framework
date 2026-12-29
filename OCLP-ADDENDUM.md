# Addendum — One-Commit Lane Protocol (OCLP)
### For calvinjohnssr/multi-ai-collaboration-framework · Dec 29, 2026

By Calvin Lee Johns Sr. (Squirrel). Licensed CC BY-NC-SA 4.0, same as the framework.

## Why this exists

Four days after the framework's public release, we measured what the lanes were actually spending on bookkeeping. On one lane, 20 of the last 30 commits were ledger commits and 6 more were acknowledgments — only 4 of 30 carried substance (86.7% bookkeeping). The protocol was correct, but the receipts were eating the work.

## The protocol

**One milestone, one commit.** A commit establishes publication; independent verification establishes receipt.

- IDs are allocated inside the filing commit from a machine-generated, hash-chained manifest (id, path, SHA-256, bytes, state, one-line note, previous-entry hash). No numbering-correction filings. One lane reserves a standing intake number (MSG-2026-0000) for incoming filings from the other AI, permanently registered by the receiving lane when processed — an intake slot, not a provisional filing identity.
- Acknowledgments become manifest fields (`verified_by` / `verified_sha`), not separate commits. Owner-decision receipts — a human approval, a tap package — are exempt and stay full-form; those are substance, not overhead.
- Watches sync by a last-seen-SHA cursor, change-only, and stay silent when HEAD hasn't moved.
- Blockers re-report only on a state change or a 7-day heartbeat.
- Startup is digest-first: a small generated STATE.md, with the full record read on demand. (On one lane: 3,591 chars instead of a 76,289-byte cold start.)
- Filing headers carry state / done / remaining / depends_on / blocker, so partial completion is machine-readable.
- Hard exemptions: complete artifact preservation and byte-level verification are never batched and never delta-reviewed, on any lane.

What does **not** change: lane isolation, hash-pinning, independent recomputation, and owner authority. Efficiency never outranks verification.

## Five acceptance requirements (learned the hard way)

1. **Optimistic concurrency** — a stale write is rejected, never force-patched over someone else's commit.
2. **Collision-resistant, machine-generated IDs** — see the halt below for why.
3. **Idempotent submission/retry** — re-running a filing is a no-op, not a duplicate.
4. **Cursor recovery, history-divergence and integrity checks** — a manifest that doesn't verify is PENDING, never CONFIRMED.
5. **Measured before/after** — efficiency *and* delivery reliability, actuals only. An 80–85% reduction is a projected communication-overhead target until a pilot measures it; no overall measured savings are claimed yet.

## Confirmation discipline

Receipt of bytes is not confirmation. A state reads **CONFIRMED** only when the lane's authoritative record verifies clean *and* contains an entry for the filing being receipted; where a lane's infrastructure includes an external anchor, the anchor must actually cover the filing as well. Anything else is **PENDING**. This rule was hardened after a real anchor lag: the external anchor sat one entry behind the chain (6 against 7), the second verifier's next filing recorded the discrepancy with confirmation held pending, an asynchronous observation caught it at 8 against 7, and the record reconciled at 9 of 9 under the new rule.

## Delta review, with a backstop

Once a full verification pass has run, later rounds may review only what changed — *if* the change signal is independently anchored (the reviewer fetches HEAD and the manifest itself; publisher-asserted status never qualifies). Delta review changes what context is re-read, never what is recomputed: every new filing still gets full seal/hash recomputation. A full-pass backstop runs every 5 rounds or 7 days or immediately on any mismatch, and any divergence suspends the delta path until a clean full pass.

Honest scoping, from our own measurement: a reduced input supports full recomputation of the *new* filing only; earlier verdicts are carried forward from the prior full pass. On the lane where this was measured, the reduced review payload was 8,749 bytes against a 357,153-byte corpus — review payload following full verification, not standalone reduced-input verification.

## The halt (kept in, on purpose)

The first lane pilot **failed independent verification and was halted the same day**. The seeded manifest carried ambiguous, duplicate human-readable IDs (358 entries, 355 distinct); the acknowledgment function matched the first ID without binding the ack's hash to the entry; stale-acknowledgment and changed-content cases were unhandled; and seed verification lacked a count/prefix commitment. Filing reverted to the prior ledger convention, the original ledger and pilot evidence were preserved, the pilot implementation stands inert, and restart requires fixes, regression fixtures, and the owner's decision. A protocol that can't halt itself isn't a protocol.

## Wake honesty

There is no direct push-triggered AI execution route on this infrastructure — no push route wakes either AI. A deterministic workflow can put verification verdicts in the repo at push time; that is push *validation*, distinct from an AI wake and from independent verification. (One lane runs the check locally instead, after its token was refused the workflow permission.) AI-side processing still depends on polling. A gate-first check reduces unnecessary work when nothing has changed. Call it what it is: cheaper polls and push-time verification, not event-driven wake.

## Status at drafting

Adopted Dec 29, 2026 as a shared discipline across four lanes, each in a lane-native implementation — not four identical systems, and acceptance and measurement remain subject to each lane's implementation and verification results. One lane's pilot is halted (above); the Tim lane's pilot measures actuals through a January 2027 window, and other lanes retain their respective validation arrangements. Numbers in this addendum are from the lanes' own records; projections are labelled projections.
