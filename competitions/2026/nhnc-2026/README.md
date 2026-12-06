# No Hack No CTF 2026

- **Dates:** **4 Jul 2026 → 6 Jul 2026 (UTC)** — upcoming (operator registered; challenges release at the start).
- **Organiser:** ICEDTEA (Taiwan). **Format:** Jeopardy. **CTFtime:** <https://ctftime.org/event/3180>.
- **Platform:** CTFd (`nhnc.ic3dt3a.org`) — **behind Cloudflare bot-protection** (see **Access** below).
- **Flag format:** `NHNC{...}`.
- flag_format: NHNC\{.*\}
- **Categories:** organiser-defined (Jeopardy) — recorded here once the board is read at the start.
- **Board:** [`STATUS.md`](STATUS.md) (generated on first intake).
- **Role:** the **currently-live event** in the lineage (Grey Cat 2026 Quals → BoroCTF → SekaiCTF 2026 → Grey Cat 2026 Finals *(concluded)* → **No Hack No CTF 2026**).

## Access — token + Cloudflare (read BEFORE intake / submit)
- **CTFd access token** is stored in **`competitions/nhnc-2026/.token`** — **gitignored, HARD RULE #3 (never committed); it is deliberately NOT written into this README.** Tooling/agents read it inline, e.g.
  `--token "$(cat competitions/nhnc-2026/.token)"` (CTFd `Authorization: Token …`).
- **Cloudflare bot-protection:** `nhnc.ic3dt3a.org` puts Cloudflare's *"Just a moment…"* challenge in front of the whole site — plain `curl`/`urllib` (and an automated browser) get the JS interstitial, **not** the API. **VERIFIED-WORKING auth combo (2026-07-01):** `Authorization: Token <.token>` **+** a fresh **`cf_clearance`** cookie (via `--cookie cf_clearance=…`) **+** a matching **User-Agent** → CTFd returns the real API (`/api/v1/users/me` → `success:true` as `gunsmith`/team 3). **The CTFd `session` cookie is NOT needed** — the token authenticates; cf_clearance only gets past the Cloudflare gate.
  - The agent already holds: the **token** (`.token`, permanent) and the **User-Agent** `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36` (stable until the operator's Chrome version changes — if so, re-grab UA too).
  - **The ONLY operator-supplied, refreshing input = `cf_clearance`.** It lasts ~30 min (Cloudflare default; also dies if the operator's IP **or** UA changes). **Claude cannot fetch it** — passing Cloudflare's bot-check is a CAPTCHA/bot-detection step Claude does not perform, and the automation browser is a separate profile that gets gate-blocked itself. The **operator** passes Cloudflare in their own browser and pastes the fresh `cf_clearance` (DevTools → Application → Cookies, or right-click → Inspect on macOS).
  - **Submission model = HOARD + BATCH (operator's choice):** the agent solves + nonce-verifies (`verify_flag`) each flag and parks it as a candidate (`meta.yml flag` set, `status` stays `solving`); when the operator is free and pastes a fresh `cf_clearance`, the agent **batch-submits the hoarded flags** + reads each verdict (correct → `solved`; wrong → re-queue). cf_clearance/session values are **ephemeral — never written to disk** (only the permanent token lives in `.token`).

> **Operator config (2026-07-01): all automation toggles ON except `hand_in`.** Full automated pipeline — intake, flag submission + verdict read, board polling, crowd-signal, writeups — subject to the Cloudflare caveat above. HARD RULE #1.1 (no platform attacks) remains inviolable regardless of toggles.

## Automation rule (download_automation)
**`download_automation: on`** — *(the `intake` skill / `platform-adapter sync` auto-pulls descriptions + handouts from the CTFd API — via the cf_clearance cookie or the browser session per **Access**.)*

## Flag submission (flag_submission)
**`flag_submission: auto`** — *(agents self-verify via the `verify_flag` nonce gate, then submit + read the platform verdict.)*

> Agents may submit a self-verified flag and read CTFd's accept/reject verdict.
> **Never relaxes HARD RULE #1.1** (no attacks on the platform — inviolable, hook-enforced).

## Board polling + auto-solve (auto_poll / auto_submit)
**`auto_poll: on`** · **`auto_submit: on`** — *(the L9b coordinator may poll the board and dispatch/submit — Cloudflare-permitting, per **Access**.)*

## Crowd-signal tier oracle (crowd_signal)
**`crowd_signal: on`** — *(best-effort read-only scoreboard solve-count oracle enriches tiering.)*

> Tiering uses the deterministic extractor (static prior; re-tiered from the Sweep's real outcomes, ADR-0033), enriched by the scoreboard solve-count oracle.

## Submission writeups (submission_writeup)
**`submission_writeup: on`** — *(this event collects organiser writeups.)*

> `on` = the `writeup` agent produces the **Submission Writeup** ticket on every verified solve (alongside the always-produced Archive Writeup).

## Hand-in ZIP (hand_in)
**`hand_in: off`** — *(operator's choice — no organiser hand-in ZIP packaged for this event; Submission Writeups are still produced.)*

## Notes
- Nested Codex challenge-folder guidance lives in `challenges/AGENTS.md` (mirror of `.claude/rules/challenges.md`).
- Token + cf_clearance are the two things the auto-pipeline needs; the token is set, the cookie is captured per-session from the operator's browser (Cloudflare).
