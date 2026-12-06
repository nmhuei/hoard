# Mango — Writeup (Archive)

- **Competition:** No Hack No CTF 2026 · Category `whale120` · Web / NoSQL · Tier T2
- **Flag:** `NHNC{db_lover_and_db_hacker_is_uuuuuuuuuuu_}`
- **Remote:** the `nhnc-whale.whale-tw.com` instancer spawns a per-team app (in the winning run: `http://nhnc2.whale-tw.com:100xx/`).
- **Name:** "Mango" = **MongoDB**.

## Challenge
A round-based guessing game backed by MongoDB. Each round the server hides a secret **`goodId`** (a Mongo `ObjectId`); to win the round you must `POST /api/round/submit` the exact hidden ObjectId. Four rounds → the flag. There is no read oracle for the hidden id, and `/api/round/submit` atomically sets `submitted:true` before checking, so a wrong guess permanently closes the round.

## Dead end (the long detour)
The intended-looking path was a **browser XS-leak / timing side-channel** against a review bot hitting internal `/graphql` — recover the id by measuring event-loop latency of all-miss vs all-candidate queries. This was pursued heavily and abandoned: the per-measurement popup/socket lifecycle was far too slow and noisy to complete a full id recovery inside the instance window (see `## Dead ends`). Host/forwarding-header `/graphql` bypasses were also closed, and submit-coercion (`$oid`, arrays, legacy 12-char strings) all returned `400 bad record`.

## The winning primitive — MongoDB ObjectId allocation-order leak (public API only)
No side-channel needed. Mongo `ObjectId`s embedded a **monotonic per-process counter**, and `createRound` inserts a fixed document layout in one `insertMany`:
```
recordDocs = [ check/admin record (the goodId), inner system records…, publicRecord ]
```
The `publicRecord` id is **returned to the client**, and the hidden `check` record's id sits at a **fixed offset** within the same contiguous allocation. Concretely, when two sessions' `insertMany` allocations land **adjacent** in the shared counter sequence, for sorted public ObjectIds `(prev, curr)`:
- `curr.checkRecordId == prev.publicRecord.id + 1`
- `curr.publicRecord.id - prev.publicRecord.id - 2 == curr.innerCount`  (with `innerCount ∈ 100..520`)

So one session's **hidden `goodId` is just `prev_public + 1`** whenever another session's round was allocated immediately before it.

## Exploit
`concurrent_objectid_batch_solve.py` (public `/api/register`, `/api/round/start`, `/api/round/submit` only):
1. Register **many** independent sessions (64 in the winning run).
2. Fire `round/start` **concurrently** so their `insertMany` allocations interleave adjacently in the ObjectId counter.
3. Sort the returned public record ObjectIds; for each adjacent pair whose inferred `innerCount` is plausible (100..520), submit `prev_public + 1` as the following session's `goodId`.
4. Repeat over the surviving sessions for all **4 rounds**.

The 64-session run cleared all four rounds and the server returned:
```
{"complete": true, "final": "NHNC{db_lover_and_db_hacker_is_uuuuuuuuuuu_}", "ok": true}   // HTTP 200
```

## Verification
The flag is the **live server's own `final` field** (not a local computation), and it **reproduced on a fresh instance** (`verify_replay_loop.py`, instance `:10006`, nonce `codex15-verify-loop-1783287990` round-tripped alongside the same flag). Failures elsewhere were probabilistic attrition (concurrency didn't align that round), never a false-positive flag. Operator-confirmed accepted.

## Dead ends (documented)
- Browser XS-leak / event-loop timing on the review-bot `/graphql` — too slow/noisy per measurement to finish inside the window.
- `/graphql` Host/forwarding-header bypass — closed.
- Submit coercion (`$oid`, candidate arrays, legacy 12-char, whitespace/case) — all `400 bad record`; one wrong submit closes the round.
