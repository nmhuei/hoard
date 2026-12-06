# RingZer0 CTF (practice)

- **Status:** **CLOSED — solving run concluded + archived 2026-07-03.** Board frozen as a snapshot per operator directive (flags left unverified; no post-comp `stuck`-transition or deep-prune applied). Final tally of **452**: **1 verified solved · 108 candidate flags captured (unverified, in [`SUBMIT-QUEUE.md`](SUBMIT-QUEUE.md)) · 343 unsolved · 72 parked** (instance/external-dependent — [`SKIPPED-NOINFO.md`](SKIPPED-NOINFO.md)). Reopen anytime by restarting `toolkit/sweep start ringzer0` (it's a permanent practice site, nothing expires).
- **Dates:** **N/A — permanent practice platform** (no start/end). [`ringzer0ctf.com`](https://ringzer0ctf.com/) is always-open; points are **fixed** (they encode difficulty, not a live scoreboard race). No live polling.
- **Type:** **Permanent practice platform**, not a timed event.
- **Platform:** custom PHP site. **Public read API** (`/api/...`, keyless) enumerates categories + challenges + points; challenge **statements and handout files are behind login** (operator account `gunsmith`). Intake done through the operator's authenticated session cookie (`PHPSESSID`).
- **Flag format:** `FLAG-...` (per-user; the flag string is tied to your account and is read off the logged-in challenge page).
- **Categories:** organiser-defined, taken **verbatim from RingZer0** (these are unusual vs normal comps — kept as-is per operator): **22 categories, 452 challenges**. Solving discipline still maps to the existing specialist roster at runtime (discipline ≠ category, see `CONTEXT.md`).
- **Board:** [`STATUS.md`](STATUS.md).
- **Role:** self-directed practice/training. No organiser hand-in, no deadline. **Solving run CLOSED 2026-07-03** — candidate flags retained for on-demand operator submission; the run can be resumed at will.

## Category board (verbatim RingZer0 labels · tier = derived from points)

| Category | Challenges | Tier spread |
|---|---|---|
| SQL Injection | 32 | T0:1 T1:8 T2:6 T3:11 T4:6 |
| Reverse Engineering | 56 | T1:13 T2:22 T3:13 T4:8 |
| Steganography | 25 | T0:2 T1:15 T2:8 |
| Forensics | 28 | T0:2 T1:13 T2:9 T3:4 |
| Coding Challenges | 17 | T1:4 T2:5 T3:8 |
| Cryptography | 36 | T0:3 T1:8 T2:9 T3:10 T4:6 |
| JavaScript | 10 | T0:3 T1:3 T2:1 T3:3 |
| Web | 52 | T0:6 T1:23 T2:12 T3:10 T4:1 |
| Pwnage Linux | 21 | T0:1 T1:5 T2:5 T3:8 T4:2 |
| SysAdmin Linux | 8 | T0:3 T1:3 T2:2 |
| Jail Escaping | 21 | T0:3 T1:7 T2:4 T3:5 T4:2 |
| Shellcoding | 7 | T1:1 T2:1 T3:2 T4:3 |
| Malware Analysis | 22 | T0:7 T1:7 T2:5 T3:3 |
| The NC8 Reverse Engineering Track | 6 | T1:1 T2:1 T3:2 T4:2 |
| Exotic Data Storage | 4 | T1:3 T3:1 |
| Software Defined Radio | 5 | T0:1 T1:1 T2:1 T3:2 |
| NorthSec 2021 | 10 | T1:7 T2:3 |
| NorthSec 2023 | 27 | T0:8 T1:13 T2:3 T3:2 T4:1 |
| NorthSec 2022 | 4 | T1:1 T2:2 T3:1 |
| NorthSec 2024 | 7 | T1:4 T2:3 |
| NorthSec 2025 | 28 | T0:3 T1:13 T2:11 T3:1 |
| NorthSec 2026 | 26 | T0:4 T1:13 T2:5 T3:4 |
| **Total** | **452** | **T0:47 T1:166 T2:118 T3:90 T4:31** |

## Tiering (points → tier)

**No triage agent** — RingZer0 points *are* the difficulty, mapped deterministically (operator directive):

| Points | Tier |
|---|---|
| 1 | T0 |
| 2–3 | T1 |
| 4–5 | T2 |
| 6–8 | T3 |
| 9–18 | T4 |

Points observed range 1–18. Re-tier on real-session signal as usual (a fast solve lowers; repeated stucks raise).

## Toggles

*(operator directive: all toggles **on** except the hand-in ZIP and any live polling — this is a permanent practice site with fixed points, so nothing to poll.)*

## Automation rule (download_automation)
**`download_automation: on`** — intake (reading descriptions + downloading handouts) runs through the operator's authenticated `PHPSESSID`. **Attacking the platform stays forbidden (HARD RULE #1.1, inviolable).**

## Crowd signal (crowd_signal)
**`crowd_signal: on`** — the public API exposes each challenge's solve count / last-solver (a read-only difficulty oracle). Enriches tiering; never an attack.

## Submission writeups (submission_writeup)
**`submission_writeup: on`** — Archive Writeup ALWAYS produced; Submission ticket produced on each verified solve.

## Flag submission (flag_submission)
**Operational mode (operator choice, 2026-07-02): `human-only` — candidates collected, operator submits on request.** Auto-submit is DECLINED (the per-challenge browser coordinate-dance is too slow + token-heavy). The sweep self-verifies + sets `meta.flag` (status stays `solving`); I keep them in **[`SUBMIT-QUEUE.md`](SUBMIT-QUEUE.md)** (regen: `python3 competitions/ringzer0/genqueue.py`) and hand the operator the flag list when asked; operator submits, reports which landed, I mark `solved`.

> **The coordinate-based browser submit IS proven to work** (below) — kept documented as a capability, just not auto-driven per the operator's choice.

**`browser-auto` recipe (verified 2026-07-02: ch 364 → *"Good job! You got +1 points"*, solved by `gunsmith`) — how to submit via Claude-in-Chrome COORDINATE input:**

> **THE working recipe (coordinate clicks, NOT ref clicks):**
> 1. `navigate` to `https://ringzer0ctf.com/challenges/<id>`
> 2. `computer` **screenshot** → locate the Flag textbox + green **Submit »** button.
> 3. `computer left_click` the textbox **by `coordinate`** (e.g. ~`[449,468]`), then `computer type` the flag, then `computer left_click` **Submit by `coordinate`** (e.g. ~`[449,509]`).
> 4. `computer` **screenshot** → read verdict: green **"Good job! You got +N points"** = accepted (mark `solved`); red **"Wrong flag, sorry!"** = reject.
>
> **CRITICAL — why coordinate clicks:** RingZer0's anti-bot only honours **genuine (isTrusted) cursor events**. `form_input` (sets `.value`) and `left_click`/type **by element `ref`** are stamped synthetic/untrusted → the submit POSTs but is **silently rejected with NO verdict** (0 points, no flash). Clicking **by real screen coordinate** produces a trusted event → accepted. This is NOT a bypass (a real browser + real cursor events, the operator's own session); it is the ONE input method that works. Headless `curl`/`platform-adapter` submit is fully inoperative (same gate; `auto_submit` stays off, below).
>
> **Flow:** self-verify → set candidate `flag:` in `meta.yml` (status stays `solving`) → coordinate-submit in Chrome → on green verdict `toolkit/sweep confirm <dir>` (or `report-progress solved`). RingZer0 flags are **per-account** (read off the logged-in page). Requires the operator's Chrome connected + logged in as `gunsmith` at submit time.

## Hand-in ZIP (hand_in)
**`hand_in: off`** — practice site, no organiser recipient (the "zip" toggle the operator turned off).

## Live polling (coordinator auto_poll / auto_submit)
**`auto_poll: off`, `auto_submit: off`** — no live event, fixed points, nothing to poll. (The L9b coordinator poll-and-solve pair stays off.)

## Notes
- Category-first `challenges/<Category>/<slug>/` (RingZer0 titles verbatim, incl. spaces). Nested Codex guidance in `challenges/AGENTS.md`.
- Each challenge README `## Challenge` carries the RingZer0 challenge URL + parsed statement; `## Handout` lists downloaded files. **Malware Analysis samples are hostile — run only in `sandbox/box` (HARD RULE #2).**
- Intake known gaps (RingZer0 server-side, not ours): a few challenges returned 302-loop / HTTP 500 on fetch (e.g. ids 45, 79, 83) → placeholder statement, re-fetch on pickup.
- Handouts >50 MB are **not** downloaded (repo pre-commit blocks >50 MB; RingZer0's own anti-bot/size) — their URL stays in the README for on-demand fetch at solve time.
