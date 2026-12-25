# Examples — a complete round trip, with fictional content

Everything in this folder is invented. "Project Alpha" does not exist;
Agent A and Agent B are placeholders for any two AI assistants. The
point of the example is the *shape* of the exchange — it is the
framework's golden transcript (Protocol §12): where the spec text is
ambiguous, conform to these.

## The files

| File | What it shows |
|---|---|
| `MSG-2026-0001.md` | A FILING: header, closed intent, effort line, structured findings with a hash-pinned evidence package, an honest NOT RUN, and a signature block. Its contents are **UNVERIFIED** the moment it is filed. |
| `MSG-2026-0002.md` | The handshake completing: receipt with pin recomputed on read-back, firsthand spot-checks, and per-finding verdicts — CONFIRMED, CONFIRMED WITH NOTE (with a gap the filer missed), and an open item carried honestly. |
| `LEDGER.md` | The append-only, hash-chained ledger entries the two messages produce. The chain hashes are real and verify under the §4.2 formula. |

## What to notice

1. **The filer marks its own work UNVERIFIED.** Belief is the
   receiver's job, after checking — never the sender's claim.
2. **The receiver recomputes, not re-reads.** The manifest count in
   Finding 1 was recounted independently; the stale heading in
   Finding 2 was located in the document itself.
3. **A NOT RUN is filed as a NOT RUN.** Check C claims nothing, so
   there is nothing to confirm — and the release decision is blocked
   until it exists. "Not tested" is a result, not an embarrassment.
4. **The note improves the filing.** CONFIRMED WITH NOTE caught a
   second occurrence of the gap that the original filer missed. The
   handshake is not ceremony; it catches things.
5. **No gate moved.** Neither message approves a release, spends
   anything, or instructs anyone. The owner's decision is still owed,
   and both parties say so.
