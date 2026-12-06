# Mango — Submission

**Flag:** `NHNC{db_lover_and_db_hacker_is_uuuuuuuuuuu_}`

**TL;DR:** "Mango" = MongoDB. Each round hides a secret `goodId` ObjectId you must submit; no read oracle. Mongo ObjectIds carry a monotonic counter, and `createRound` inserts `[checkRecord(goodId), inner records…, publicRecord]` in one `insertMany`, returning only the `publicRecord` id. Register many sessions and `round/start` **concurrently** so allocations interleave; for sorted adjacent public ids `(prev,curr)`, the hidden `curr.goodId == prev.publicRecord.id + 1` (with `curr.publicRecord.id - prev.publicRecord.id - 2 == innerCount ∈ 100..520`). Submit that across 4 rounds → flag. Public API only (`/api/register`, `/round/start`, `/round/submit`); no side-channel. Live server returned the flag and it reproduced on a fresh instance. Script: `solve/concurrent_objectid_batch_solve.py`.
