# Migurimental — Web

**Flag:** `SEKAI{7h3_l33k_15_b4ck_7h3_cr0wd_15_ch33r1ng_4nd_7h3_c0nc3r7_c4n_f1n4lly_b3g1n_m1ku_m1ku_b34mmmmmmmmmmmm}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

Three independent Next.js 16.2.9 edge-vs-node parser differentials, chained without any secret
material. (1) The edge adapter's `nxtP` key rewrite overrides `id` for middleware only — lets us
pass the id-check while getSSP renders miku's QR, leaking her `ticket_uuid`. (2) Duplicate cookie
resolution disagrees between edge (last-wins) and Node.js (first-wins) — lets us pass the
middleware ticket-check while getSSP fetches miku's record for the first flag half. (3) The
`assetPrefix: '/cdn'` data route `GET /cdn/_next/data/<buildId>/index.json` bypasses the middleware
matcher entirely, giving the second half. CVE-2025-29927 is patched and is a dead end.

## 3. Model + time

Autonomous **claude-opus-4-8** launcher session (`attempt-claude-02`). Wall-clock: approximately
one session day (2026-06-28). Earlier GPT-5.5 Pro attempts (`attempt-gpt-01`, `attempt-gpt-02`)
and an earlier claude session (`attempt-claude-01`) were dead ends on the patched CVE-2025-29927
route; the winning session started from source-code differential analysis on the local docker oracle.

## 4. Steering / prompts

None after initial challenge intake — the winning session was fully autonomous. Human intervention
was limited to: dropping the handout into `_inbox/`, running the intake + triage pipeline, launching
the codex/claude solver sessions, and submitting the self-verified flag through the rCTF
platform-adapter. The correction note in `README.md` (`## Analysis`) flagging CVE-2025-29927 as
patched was written by an earlier claude main-session probe (live HTTP test) and fed into the
handoff zip for `attempt-claude-02`.
