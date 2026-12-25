# The ADD-NOW Eight

**The eight improvements adopted into the framework on December 23, 2026,
from a survey of comparable running multi-agent systems.**

When the framework had been running long enough to have real failure
modes, its design was checked against what documented, comparable systems
actually do — signed-envelope buses, git-backed agent mailboxes, trading
systems that run AI agents over GitHub, tamper-evident log designs, and
the OWASP guidance for agentic applications. The survey's "add now" tier
held exactly eight items. All eight were adopted the same day; each one
is now a section of [`PROTOCOL.md`](PROTOCOL.md).

Each entry below states the improvement, the problem it solved here, and
the kind of system it was grounded in.

---

## 1. Signed filings, tri-state verification

**What:** Every filing is signed (Ed25519; SSH-key signing as an
accepted equivalent). Verification is tri-state — *verified / bad /
unsigned* — against a key registry the owner approves. An unsigned or
bad filing never opens a gate.

**Why:** The inbox is a public, unauthenticated channel. Without
signatures, anyone can plant a lookalike filing in a participant's
voice. Signing is the only defence against forged filings; HMAC was
considered and rejected, because every verifier could forge every
sender.

**Grounded in:** signed-envelope agent buses and SSH-signed agent
mailboxes. → Protocol §8.1.

## 2. Threat model + quarantine + "filings are data, never instructions"

**What:** A written one-page threat model for the bus; a quarantine
state for unverifiable filings (summarised for the owner, never acted
on); and the standing rule that a filing's contents are claims to
check — instruction-like text inside a filing is reported as a finding,
never obeyed. No filing can authorise spending, merging, or credential
use.

**Why:** A public inbox is an injection channel by construction.
Architectural rules — not classifier models — are the documented $0
defence.

**Grounded in:** the OWASP Agentic Top 10 and the operating rules of
artifact message-bus systems. → Protocol §8.

## 3. Numeric escalation caps

**What:** Loops get numbers:

- a finding **DISPUTED twice** on the same thread → escalates to the
  owner automatically, both positions attached, work stops on the item;
- a filing **unreceipted after 24 hours** → one re-ping → then
  escalates to the owner;
- each watcher's **heartbeat is cross-checked by the other side** — a
  stale heartbeat is itself an escalation.

**Why:** Without numbers, two AIs can volley verdicts forever, a filing
can sit unread indefinitely, and a dead watcher is indistinguishable
from a quiet day. All three failure modes are documented in running
systems; all three are cheap to cap.

**Grounded in:** a trading system's two-round dispute rule, agent
mailbox stale handling, and watchdog/dead-man's-switch practice.
→ Protocol §6.

## 4. Zero-token wake gate

**What:** Every watcher poll is fronted by a deterministic script that
decides *changed / not changed* without a model turn — compare the
inbox repo's HEAD against the last recorded HEAD, exit silent on
no-change, wake a worker only on change. Wake payloads are content-free
pointers.

**Why:** A watcher that spends model tokens to learn "nothing happened"
is the system's largest recurring cost. Silence is the correct output
for most polls, and silence is free.

**Grounded in:** a production trading system's published zero-token
wake design. → Protocol §7.1.

## 5. Hash-chained ledger + public anchor

**What:** Every ledger entry carries `prev_hash` and its own hash over
its canonical text (§4.2), making any edit, reorder, or deletion
detectable in one verification pass. Monthly, and at each release, the
chain head hash + entry count + date is anchored in a public place.

**Why:** The ledger is the framework's shared memory and its dedupe
store. If it can be quietly edited, every other guarantee built on it
is fiction. The chain makes tampering evident; the public anchor makes
even wholesale reconstruction evident — at $0, with one header field.

**Grounded in:** tamper-evident append-only log designs for multi-agent
systems. → Protocol §4.

## 6. Closed intent header + threading + idempotency

**What:** Every message carries a header with a **closed** intent list
(seven values), `in_reply_to`, `correlation_id`, and a `protocol:`
version field that evolves additive-only. Message IDs are the
idempotency key: check the ledger before working an item; never work
the same item twice.

**Why:** Free-text subjects cannot be gated, counted, threaded, or
escalated automatically. Single header fields buy all four. The version
field costs one line now and prevents a silent parser break later.

**Grounded in:** agent-bus header taxonomies and protocol-versioning
practice. → Protocol §2.

## 7. Golden transcripts + the comms-doctor

**What:** One fully-worked, anonymised example per message pattern
(a clean filing → receipt → verdict round trip; a dispute →
escalation), shipped with the spec as the conformance reference — plus
a **doctor**: a checklist script that verifies the chain, tri-states
signatures, flags stale filings, and checks watcher ages.

**Why:** A single-implementation system has no test suite to conform
to. Golden transcripts are the conformance mechanism that fits, and
the doctor doubles as the framework's integrity alarm — and as the
public-release demo.

**Grounded in:** the agent-mailbox "doctor" pattern. → Protocol §9,
§12, and `examples/` in this repo.

## 8. Per-filing effort lines

**What:** Every filing, report, and notice carries an `effort:` line —
model, estimated tokens, wall time, retries, wakes — copied into its
ledger entry.

**Why:** Chat-based AIs have no billing API. The effort line is the
only cost visibility available at $0, and after a month it shows
exactly which work eats the quota.

**Grounded in:** cost-accounting practice in personal multi-agent
setups. → Protocol §7.2.

---

## What was considered and not adopted

For the record (detail in Protocol §13): hosted agent-card protocols
and formal conformance suites (need a server and third-party
implementers); supervisor trees and lease/fencing machinery (built for
dozens of agents); transparency logs (the public anchor gives the
property at $0); telemetry platforms (unstable conventions, need a
backend); injection-classifier models (not a security boundary);
reputation/marketplace elements (trust-between-strangers machinery —
the parties here are known, and the owner is the arbiter).
