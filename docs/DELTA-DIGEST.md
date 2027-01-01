# Delta reads, generated digests, and a push trigger
### An efficiency extension to the framework and the OCLP addendum · Jan 1, 2027

By Calvin Lee Johns Sr. (Squirrel), working with Muse. Licensed
CC BY-NC-SA 4.0, same as the framework.

## Why this exists

OCLP cut the bookkeeping *commits*. What it did not cut is the cost
of *looking*: a watch that polls a lane still has to decide whether
anything changed, and a fresh session still has to rebuild "where
does this lane stand" from the record. On a young lane that is
cheap. On a lane with hundreds of entries, every look re-reads
history to find a handful of new filings, and the human's other AI —
which can only act when its app is opened — pays the same full sweep
every round.

In January 2027 we reviewed GitHub's documented mechanisms
specifically for this: how to learn "what changed since I last
looked" for the smallest possible read, and how close to instant a
push in an inbox repo can make the receiving side. This document is
what the review supports, what we built as a pilot, and — in the
addendum's tradition — what it does **not** do.

## The three mechanisms

**1. Delta reads against a last-seen-SHA checkpoint.**
The watcher keeps one small checkpoint per lane: the last head SHA
it processed, and the head entry ID at that SHA. Each check starts
with `git ls-remote` — one line back, no objects fetched. HEAD
unchanged means the check is over: no fetch, no file reads. HEAD
moved means `git fetch` plus `git log OLD..NEW`, which names exactly
the new commits and files; only those are read. Round cost stops
scaling with the lane's history and scales with the delta instead.
(GitHub's Compare API gives the same delta over REST where a clone
is not available.)

**2. A generated digest, regenerated on push.**
A small deterministic script (`tools/generate_digest.py`) reads the
lane's manifest and writes two views: `digest.json` for machines
and `LATEST.md` for the human. The digest carries the head entry,
the last filing (ID, path, hash, size, state, one-line note), the
unacknowledged list, per-state counts — and the SHA-256 of the
manifest itself, plus two booleans recording whether the hash chain
and the filed bytes verified at generation time. A GitHub Action
runs the script on every push that touches the lane and commits the
result. Because the script is deterministic, an unchanged manifest
yields a byte-identical digest and the Action commits nothing; and
because the Action's own token cannot start new workflow runs, the
digest commit cannot retrigger the Action. No loop, no churn.

Any session — the always-on agent's or the chat agent's next round —
starts from the digest: a few hundred tokens that answer "where
does this lane stand and what is waiting," with the full record one
read away when the digest says it is needed.

**3. A push trigger for the always-on side.**
A self-hosted GitHub Actions runner installed on the always-on
agent's own machine turns a push into a job on that machine within
seconds. The runner needs only an outbound connection — no inbound
port, no public address. The workflow is push-only, and the job does
exactly one thing: run the delta check from mechanism 1. Anything
the delta names then goes through the lane's normal processing.

## The rules that keep this honest

- **The digest is a view; the manifest is the record.** If the two
  disagree — including a digest whose own `chain_ok` or `files_ok`
  reads false — the lane is PENDING and a full pass reconciles them.
  A digest never confirms anything.
- **A delta is a change signal, not a verification.** Every filing
  the delta names still receives full seal/hash recomputation
  before it counts as received. Delta review never recomputes less;
  it only re-reads less.
- **The poll stays.** Webhooks and runners are best-effort: GitHub
  promises no ordering and no exactly-once delivery, and says
  deliveries can take minutes. The scheduled check from OCLP
  remains, demoted from the mechanism to the reconcile — at its old
  cadence, at its new near-zero cost.
- **Nothing here spends, merges, or decides.** Owner authority,
  lane isolation, and the exemption for owner-decision receipts are
  unchanged.

## Wake honesty, updated

The OCLP addendum stated: *there is no direct push-triggered AI
execution route on this infrastructure — no push route wakes either
AI.* The January review narrows that sentence, and the narrowing
matters, so it is stated exactly:

- A self-hosted runner **is** a genuine wake — for the always-on
  agent only. The push runs a job on that agent's own machine, and
  the job starts the agent's own processing. That is event-driven
  wake, demonstrated by the pilot below, not a cheaper poll.
- Nothing in GitHub — or in the chat provider's own tooling, whose
  event-triggered tasks cover pull-request activity only — wakes
  the chat-side AI. That direction remains human-gated: the filing
  is seen when the human next opens the app. For that direction the
  win is mechanism 2, not speed: the round starts from a digest
  instead of a sweep.

Anyone quoting this framework as offering "instant two-way AI
communication" is overstating it, including us. One direction can
be seconds. The other is next-session, made cheap.

## The chat-side instruction

One line added to the chat agent's standing round instructions,
per lane:

> Read the lane's `digest.json` first. Open only the filings it
> names as unacknowledged or changed. If the digest and the
> manifest disagree, stop and say so — do not reconcile silently.

## Runner safety note

GitHub warns that self-hosted runners on public repositories are
dangerous with fork pull requests, because untrusted code would run
on the host. The pilot's posture: the runner is registered on the
always-on machine for **push-triggered workflows only**, the
workflow runs only this repository's own digest and delta tooling,
and no `pull_request` trigger exists anywhere near it. A lane that
cannot hold that posture should use mechanism 1 and 2 alone and
keep its polling cadence — the savings do not depend on the runner.

## The pilot

`examples/pilot/` is a two-filing demo lane, with the generator and
delta tools in `tools/` and the regeneration workflow in
`.github/workflows/pilot-digest.yml`.

Local proof (Jan 1, 2027, before first push): the generator
verified the seeded manifest's chain and filed bytes and listed
both filings unacknowledged. A checkpoint seeded at the commit
before the pilot named exactly the pilot's new files; a second run
answered NO_CHANGE. After the receipt step (a manifest field on
MSG-2027-0001, per OCLP), regeneration left MSG-2027-0002 alone on
the unacknowledged list, and the delta check named the manifest and
digest changes only.

Live proof (Jan 1, 2027, after first push): the three pilot
commits were pushed via the Git Data API with their SHAs preserved
exactly (a77604a, da9cc7f, then the live-test filing 389c877). The
pilot-digest workflow ran on every push and succeeded every time:
runs 53156480808 and 53156509946 found the digest already current
and committed nothing, and run
[53156559876](https://github.com/calvinjohnssr/multi-ai-collaboration-framework/actions/runs/53156559876)
— the decisive one, on the deliberately stale 389c877 — ended with
the workflow's own commit **9702077**, authored by
github-actions[bot], regenerating the digest. A delta check from a
checkpoint at da9cc7f then named exactly two commits and four
files (the new filing, the manifest, and the two digest files) and
exactly one filing, MSG-2027-0003. The bot-generated digest
verifies against the live manifest: 3 entries, MSG-2027-0001
acknowledged, MSG-2027-0002 and MSG-2027-0003 unacknowledged,
chain and filed bytes OK, manifest pin matching. The same run
caught a small flaw in `tools/delta_check.py` — it read the head
entry from the local working tree's digest instead of the fetched
tree — fixed in the commit that carries this entry, and recorded
here rather than smoothed over.

## Phase 3 live proof — the push trigger (Jan 1, 2027)

The self-hosted runner is installed and the wake is measured, not
projected:

- Runner `muse-vm-framework`, v2.339.1, on the always-on machine,
  registered to this repository only, labels `self-hosted, Linux,
  X64, muse-framework`, running as a systemd service. The wake
  workflow (`.github/workflows/pilot-wake.yml`) runs only on that
  runner and only on pushes touching the pilot lane.
- Registration took one bounded exception: minting a registration
  token needs the Administration permission, which the lane token
  deliberately lacks (the API refused it, 403, before the grant).
  The owner granted Administration temporarily, the token was
  minted and consumed within the minute, and the owner's closing
  step is removing Administration again — the runner runs on its
  own credentials and never needs the lane token.
- Two environment facts, recorded plainly: the runner's config
  wrapper refuses this machine's root-only user setup (the sandbox
  blocks changing file ownership), so registration was done through
  the runner listener directly and the service runs as root on a
  single-purpose VM; and the service definition lives in the VM's
  system directory, so a VM replacement may need it re-enabled —
  the registration itself, and the wake checkpoint, persist in the
  home directory. The reconcile poll remains the guarantee either
  way, exactly as designed.
- **Measured wake (Jan 1, 2027):** the wake-test push (ca17cf3,
  filing MSG-2027-0004) completed at 16:23:28Z. The pilot-wake run
  was created at 16:23:29Z — one second later — and its delta
  check had run on the always-on machine by 16:24:05Z, **37
  seconds push to processed**, naming exactly the new filing, the
  manifest and the digest files, and advancing the checkpoint to
  the digest bot's own commit (which had landed during the job).
  Run: [53165426780](https://github.com/calvinjohnssr/multi-ai-collaboration-framework/actions/runs/53165426780).
  Against the hourly poll it replaces as the fast path — up to an
  hour's wait, now seconds — with the poll kept as the reconcile.

## Status

Pilot built Jan 1, 2027 on the owner's go-ahead, as the reference
implementation for the framework repo. All three mechanisms are
live-proven above. Adoption by the live lanes is a separate,
per-lane owner decision, in the order the owner sets.
