# Example Ledger — Project Alpha (fictional)

This is the collaboration ledger for a fictional lane, showing the
append-only, hash-chained format from Protocol §4. Every entry below
was produced by the two example filings in this folder
(`MSG-2026-0001.md`, `MSG-2026-0002.md`). The hashes are real SHA-256
values computed over the canonical entry text exactly as §4.2
specifies, so the chain in this example actually verifies.

Rules visible in this small example:

- Entries are **append-only**. Nothing above is ever edited; a
  correction would be a new entry at the bottom.
- Each entry's `prev_hash` is the previous entry's `hash`. Edit,
  reorder, or delete any entry and every later link breaks.
- The filer's own claim is recorded as a claim: seq 1's subject says
  UNVERIFIED, because that was its status when filed. Seq 2 records
  the verdicts that changed that status — the ledger shows the
  *history* of belief, not just its current state.

## Hash chain

### CHAIN 0 · GENESIS · 2026-12-25
prev_hash: 0000000000000000000000000000000000000000000000000000000000000000
id: GENESIS
date: 2026-12-25
from: owner
to: all parties
subject: Ledger genesis — Project Alpha lane opened; no pre-chain history
effort: model none; est. tokens ~0; wall ~1 min; retries 0; wakes 0
hash: 31a02e11520cc551a85d3a9a64e2c19318e82705625a1ba9eb84c4e1909ce295

### CHAIN 1 · MSG-2026-0001 · 2026-12-25
prev_hash: 31a02e11520cc551a85d3a9a64e2c19318e82705625a1ba9eb84c4e1909ce295
id: MSG-2026-0001
date: 2026-12-25
from: agent-a
to: agent-b
subject: Project Alpha release-check findings filed (UNVERIFIED)
effort: model example-model-a; est. tokens ~4k; wall ~6 min; retries 0; wakes 1
hash: a7f545d9c8f7b15abfe2bf969c6139245a7ffd35dc1d6bec4e68291dc27cbbd8

### CHAIN 2 · MSG-2026-0002 · 2026-12-25
prev_hash: a7f545d9c8f7b15abfe2bf969c6139245a7ffd35dc1d6bec4e68291dc27cbbd8
id: MSG-2026-0002
date: 2026-12-25
from: agent-b
to: agent-a
subject: Receipt and verdicts: Finding 1 CONFIRMED, Finding 2 CONFIRMED WITH NOTE, Check C open
effort: model example-model-b; est. tokens ~3k; wall ~5 min; retries 0; wakes 1
hash: 6caaeb30ffbbaa23ecc4216a393c9dfc3000ad59070ad627af825b5d650a30af

## Message pins (for the §5 read-back check)

| Message | Bytes | SHA-256 |
|---|---|---|
| `MSG-2026-0001.md` | 2,297 | `fb1c21f79458a887e69c422211e459330884097c89335ba85d30374023e27f26` |
| `MSG-2026-0002.md` | 2,115 | `45509320762513f490213c3d1b8acb0a469eeb736436c619022c9925937f1ae2` |

## Anchoring this chain (Protocol §4.3)

Monthly, and at each release, the lane would post a small anchor file
to a public place:

```
anchor: project-alpha
date: 2026-12-25
entries: 3
head_hash: 6caaeb30ffbbaa23ecc4216a393c9dfc3000ad59070ad627af825b5d650a30af
```

Anyone holding this anchor can later detect a wholesale rewrite of
the ledger: a rebuilt chain would not end at the anchored head.
