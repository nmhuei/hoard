# SekaiCTF 2026

- **Dates:** **Sat 27 Jun 2026 16:00 → Mon 29 Jun 2026 16:00 (GMT+8)** (Sat 27 Jun 08:00 UTC → Mon 29 Jun 08:00 UTC, 48h).
- **Platform:** rCTF — jeopardy-style — `https://ctf.sekai.team` (API `/api/v1/challs`; submit `/api/v1/challs/<id>/submit?flag=`). *(Originally documented as CTFd; corrected at intake 2026-06-27 — the live board is rCTF, auto-detected by the platform-adapter.)*
- **Flag format:** `SEKAI{...}` (regex `SEKAI\{[^}]+\}`).
- **Categories:** organiser-defined (Project SEKAI): **Web · Reverse · Pwn · Cryptography · Misc · Blockchain · Game**. Crypto-heavy; forensics-style and AI-style challenges file under **Misc** (their own Discipline specialist still owns them — see `CONTEXT.md`).
- **Board:** [`STATUS.md`](STATUS.md).
- **Role:** the competition this suite was built for (the greenfield rebuild folded into this repo, 2026-06-27); **concluded 2026-06-29**.
- **Auth:** the team API token is in `competitions/sekaictf-2026/.token` (gitignored — HARD RULE #3, never committed). Pass it to the adapter/crowd-signal as `--token "$(cat competitions/sekaictf-2026/.token)"`.

> **Operator config: full automation this event (concluded 2026-06-29)** — all toggles were ON except the hand-in ZIP. *(The toggle records below are this event's historical config, kept for the archive.)*

## Automation rule (download_automation)
**`download_automation: on`**  — *(intake — reading descriptions + downloading handouts — is permitted; HARD RULE #1 / ADR-0004.)*

> The `intake` skill / `platform-adapter sync --comp sekaictf-2026 --url https://ctf.sekai.team --token "$(cat competitions/sekaictf-2026/.token)"` may auto-pull challenges into the tree.

## Flag submission (flag_submission)
**`flag_submission: auto`**  — *(operator opted into auto-submission for this event.)*

> Agents self-verify a flag (the `verify_flag` nonce gate) and then **submit it directly** via the
> platform-adapter (`platform-adapter submit … --confirm`), read the accept/reject verdict, and on
> `correct` set `meta.yml` `flag` + `status: solved` + `solved_by` themselves. **Never relaxes HARD
> RULE #1.1** (no attacks on the platform — inviolable, hook-enforced). NOTE: the `ban-risk-guard`
> Bash hook still blocks *raw* `curl` to any `/submit`/`submission`/`flag=` endpoint on the platform host
> (covers rCTF's `/api/v1/challs/<id>/submit?flag=`) — submit through the **adapter** (the blessed,
> in-tool-gated path), not raw curl.

## Board polling + auto-solve (auto_poll / auto_submit)
**`auto_poll: on`** · **`auto_submit: on`**  — *(the L9b coordinator may watch the board + auto-dispatch + auto-submit.)*

> `auto_poll: on` → the `coordinator` (via the platform-adapter) watches the board and auto-dispatches
> solvers for `new` challenges; `auto_submit: on` (with `flag_submission: auto`) → it submits
> self-verified flags. Start it with the token, e.g.
> `toolkit/coordinator run --comp sekaictf-2026 --url https://ctf.sekai.team --token "$(cat competitions/sekaictf-2026/.token)"` (use `--dry-run` first to see the plan).

## Crowd-signal tier oracle (crowd_signal)
**`crowd_signal: on`**  — *(best-effort, gracefully-degrading — ADR-0025 / D9.)*

> A single polite read-only GET of the scoreboard's solve counts as a tier oracle —
> `toolkit/crowd-signal fetch sekaictf-2026 --url https://ctf.sekai.team --token "$(cat competitions/sekaictf-2026/.token)"` populates `.crowd.json`. Degrades silently if unreachable. Read-only intake, not an attack.

## Submission writeups (submission_writeup)
**`submission_writeup: on`**  — *(per-challenge organiser tickets produced on every verified solve.)*

> `on` = the `writeup` agent produces the **Submission Writeup** ticket per verified solve (alongside
> the always-produced Archive Writeup).

## Hand-in ZIP (hand_in)
**`hand_in: off`**  — *(no organiser hand-in ZIP for this event.)*

> Gates `procrastinators-sekaictf-2026-writeup.zip` (`toolkit/package-submissions.sh sekaictf-2026`).
> **`off`:** no hand-in ZIP. Independent of `submission_writeup` (tickets are still produced, just not packaged).

## Notes
- Nested Codex challenge-folder guidance lives in `challenges/AGENTS.md` (mirror of `.claude/rules/challenges.md`).
- **Ran concurrently with Grey Cat 2026 Finals** (`competitions/greycat-2026-finals/`) — during the live window that event was fully manual, this one fully automated; both have since concluded (Grey Cat Finals wrapped up + archived 2026-07-01).
