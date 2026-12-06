# R3CTF 2026

- **Dates:** **4 Jul 2026 02:00 UTC → 6 Jul 2026 02:00 UTC** (48 h; 10:00 → 10:00 CST/UTC+8) — **runs concurrently with [No Hack No CTF 2026](../nhnc-2026/README.md)** (both live over the 4–6 Jul window).
- **Organiser:** **r3kapig** (top-tier team). Billed as *"the final Jeopardy-style edition of the R3CTF series."* **Format:** Jeopardy, online. **CTFtime:** <https://ctftime.org/event/3149> (weight **35.95**). **Discord:** <https://discord.gg/hsRa7X9hph>.
- **Platform:** **ret2shell** ("回归终端") — a **custom** Go/SolidJS platform by *Reverier-Xu* (<https://github.com/ret2shell/ret2shell>), **NOT CTFd/rCTF**. Served by Caddy at [`ctf2026.r3kapig.com`](https://ctf2026.r3kapig.com/); SPA front-end, API under **`/api/user/…`** + **`/api/game/…`** (login-gated — see **Access**). The L9 `platform-adapter` has **no ret2shell plug yet** → intake/submit is custom/manual until the API is mapped at event start.
- **Flag format:** **`R3CTF{...}`** (consistent across the series — e.g. 2025 `R3CTF{Eglise-Notre-Dame-de-Chine-Cyril-David}`; confirm at first solve).
- **Categories:** **not disclosed pre-event by design.** Organiser's hedged list: *"may include, without limitation, Web, Crypto, Pwn, Reverse, Misc, Forensics, Blockchain, and more."* (2025 ran Pwn/Web/Crypto/Reverse/Blockchain/Misc/Forensics.) Recorded here **once the board is read at the start**.
- **Board:** [`STATUS.md`](STATUS.md) (generated on first intake).
- **Role:** a **second concurrently-live event** in the lineage, alongside NHNC (Grey Cat 2026 Quals → BoroCTF → SekaiCTF 2026 → Grey Cat 2026 Finals *(concluded)* → RingZer0 *(closed)* → **No Hack No CTF 2026 + R3CTF 2026** *(both live 4–6 Jul)*).

## Bracket — LLM-assisted (read this)
- **The operator competes in R3CTF's LLM-ASSISTED bracket** — agent-driven (Claude + Codex) solving is the **sanctioned** method for this division. This is the intended use of the whole workspace; solve at full capability.
- **⚠ Writeup-Prize eligibility caveat:** R3CTF's opt-in **Writeup Prize** track (10 × \$300 + Binary Ninja licences) requires writeups that are **entirely HUMAN-WRITTEN (no AI-generated content)**. Our `writeup` agent produces **AI-written** archive writeups → they are for **our internal archive ONLY and are NOT eligible** for the R3CTF Writeup Prize. `submission_writeup` stays `on` for our own record; **do not submit an AI writeup to the R3CTF prize track.** Scoreboard placing (flags) is unaffected by this — it only concerns the separate writeup prize.

## Access — identification code + login-gated ret2shell (read BEFORE intake / submit)
- **Credentials live in the gitignored `competitions/r3ctf-2026/.env`** (`*.env` → **HARD RULE #3, never committed**): Bearer JWT (`R3CTF_TOKEN`), account `R3CTF_USERNAME`/`R3CTF_PASSWORD` (Basic-auth fallback), and `R3CTF_ID_CODE=069584` (registration/team identifier — **not** the API auth).
- **Access-capability test (2026-07-03) — FULLY headless-automatable, far easier than NHNC:** **no Cloudflare, no captcha on the API, plain `curl` returns real JSON.** Server `ret2shell 3.11.2`; **R3CTF = game `id 1`** (`start_at` = 2026-07-04 02:00 UTC). **Auth = `Authorization: Bearer <JWT>`** *or* `Basic base64(account:password)` — no cookies, no CSRF.
- **✓ AUTH VERIFIED (2026-07-03):** **both** the Bearer JWT **and** Basic (user:pass) authenticate; operator is on team **`procrastinators`** (team **id 179**, tag `#0000b3`, game 1), account email-verified. Gated endpoints currently return **`403 game has not started`** (auth accepted — only the clock blocks them); they open at **02:00 UTC 4 Jul**. **No further operator setup needed — automation is wired and waiting on event start.** (The JWT expires 2026-07-04 11:47 UTC → refresh via the `Set-Token` rotation header or re-paste; Basic auth never expires as the durable fallback.)
- **PUBLIC (no auth — works now):** scoreboard `GET /api/game/1/team` (per-challenge solve counts via `history[].challenge_id` → drives **`crowd_signal`**), event info `GET /api/game` + `/api/game/1`, announcements `GET /api/bulletin`, user list. **Board/solve-count polling needs NO session.**
- **GATED (Bearer/Basic + team — `procrastinators`/179 is set):** challenge list `GET /api/game/1/challenge`, challenge detail, and **submit** `POST /api/game/1/challenge/<cid>/submit` body `{"content":"<flag>"}` — **async**: poll `GET …/submit?id=<sid>` until `solved` is `true|false`; cap **≤10 submits/user/5 min** (else HTTP 429).
- **Never relaxes HARD RULE #1.1** — no attacks on the platform (inviolable, hook-enforced). Connecting to a *challenge's own* service to solve it is always allowed.

## Automation rule (download_automation)
**`download_automation: on`** — *(intake pulls descriptions + handouts from the ret2shell API via the operator's session; the `platform-adapter` needs a ret2shell plug or a manual pass, mapped at event start.)*

## Flag submission (flag_submission)
**`flag_submission: auto`** — *(agents self-verify via the `verify_flag` nonce gate, then submit + read the platform verdict — subject to the Access/session caveat above.)*

> Agents may submit a self-verified flag and read ret2shell's accept/reject verdict. **Never relaxes HARD RULE #1.1** (no attacks on the platform — inviolable, hook-enforced).

## Board polling + auto-solve (auto_poll / auto_submit)
**`auto_poll: on`** · **`auto_submit: on`** — *(the L9b coordinator may poll the board and dispatch/submit — session-permitting, per **Access**.)*

## Crowd-signal tier oracle (crowd_signal)
**`crowd_signal: on`** — *(best-effort read-only scoreboard solve-count oracle enriches tiering.)*

## Submission writeups (submission_writeup)
**`submission_writeup: on`** — *(the `writeup` agent produces the Submission Writeup ticket on every verified solve, alongside the always-produced Archive Writeup. **For our archive only — see the Writeup-Prize caveat above; AI writeups are NOT submitted to R3CTF's prize track.**)*

## Hand-in ZIP (hand_in)
**`hand_in: off`** — *(operator's choice — no organiser hand-in ZIP packaged; the "zip" toggle turned off.)*

## Notes
- Category-first `challenges/<Category>/<slug>/` (organiser labels, recorded at intake). Nested Codex guidance in `challenges/AGENTS.md` (mirror of `.claude/rules/challenges.md`).
- ret2shell is a **new platform** for us — its API map + auth model land in **Access** after the access-capability test; `docs/platform.md` tracks adapter support.
- Runs **in parallel with NHNC** — two live boards over the same 4–6 Jul window; the sweep/launcher point at one comp dir at a time (`toolkit/sweep start r3ctf-2026`).

## ret2shell API map (mapped at event start 2026-07-04 — use for intake/instance/submit)
Base `https://ctf2026.r3kapig.com`, game `1`. **Auth: use Basic — `curl -u "$R3CTF_USERNAME:$R3CTF_PASSWORD"`** (never expires, works for API + instances + submit). **⚠ The Bearer JWT died 2026-07-04 ~13:00 UTC** (rotated/revoked server-side → 401 even though its `exp` hadn't passed); `R3CTF_TOKEN` is now blank — do NOT send `Authorization: Bearer`. All creds in gitignored `.env`. (To restore Bearer, re-paste a fresh browser `account.token` into `R3CTF_TOKEN`.)
- **Challenge list:** `GET /api/game/1/challenge` → `[[ {id,name,content,score,score_rule,tag,...}, ... ], N]`. Detail: `GET /api/game/1/challenge/<cid>` (`content` = markdown description; **categories NOT disclosed** — inferred locally).
- **Attachments:** `GET /api/game/1/challenge/<cid>/file` → `[{"folder":"static","file":"<name>"}]` (player view — do NOT pass `?all=true`, that's admin-only → "permission denied"). Download: `GET /api/game/1/challenge/<cid>/file?folder=static&file=<name>` (raw bytes; use `curl --get --data-urlencode`).
- **Dynamic instance (remote challenges):** `POST /api/game/1/challenge/<cid>/instance` spins up; `DELETE …/instance` tears down; `GET /api/game/1/instance` lists YOUR running instances → `exposed_ports[].address` = `challenge.ctf2026.r3kapig.com:<port>` to connect. Instances are ephemeral (renewable) → spin up on demand at solve time, don't hardcode host:port.
- **Submit (async):** `POST /api/game/1/challenge/<cid>/submit` body `{"content":"<flag>"}` → returns submission id; poll `GET …/submit?id=<sid>` until `solved` is `true|false`. Cap **≤10 submits/user/5 min** (HTTP 429). `flag_submission: auto` → agents self-verify (verify_flag nonce gate) then submit + read verdict. **HARD RULE #1.1 inviolable — never attack the platform.**
- Other real routes: `/hint` (empty), `/history`, `/submission`, `/env`. Flag format `R3CTF{...}`.
