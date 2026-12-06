# Junior.Crypt 2026 (GRODNO::CTF)

- **Dates:** **2026-07-11 09:00 UTC → 2026-07-12 09:00 UTC (24h; 17:00 Sat → 17:00 Sun SGT)**.
- **Organiser:** Grodno State University (GrSU), Belarus — Faculty of Mathematics (`mf.grsu.by`); CTFtime team **Beavers0**. **Format:** Jeopardy · online · teams up to 3.
- **CTFtime:** https://ctftime.org/event/3335/
- **Platform:** **custom "GRODNO::CTF" web app** at `https://ctf-spcs.mf.grsu.by` (this game = `/games/2`). It is a **JS-rendered SPA** — plain `curl`/WebFetch see only the `GRODNO::CTF` title, no API/board is scrapeable without the running app. **NOT** CTFd/rCTF, so the `platform-adapter` has no ready adapter — intake is **manual/browser-driven** until the API shape is learned at the board (see **Access**).
- **Flag format:** capture it from the first challenge / rules page at open (not documented pre-open).
- **Categories:** Crypto · Forensics · Misc · OSINT · PWN · Reverse · Web (organiser-defined, confirmed via CTFtime).
- **Board:** [`STATUS.md`](STATUS.md) (generated on first intake).
- **Role:** next live event in the lineage (… No Hack No CTF 2026 + R3CTF 2026 *(concluded)* → **Junior.Crypt 2026**).

> **Naming:** the event is **Junior.Crypt** (an annual GrSU crypto/security olympiad, ~10 yrs running) on the **GRODNO::CTF** platform; organised at Grodno State University, CTFtime team **Beavers0**. (The server hostname below is the organiser's own web address, not our naming.)

## Access — read BEFORE intake / submit
- **Board is a custom JS SPA:** `https://ctf-spcs.mf.grsu.by/games/2` renders only `GRODNO::CTF` to plain fetches; challenges + API surface are only visible in the running app once logged in. **Intake is a comp-morning step** (read the live board via the operator's authenticated browser session).
- **Auth/token:** captured when the operator logs in at open. When a login/session/API token exists, store it in **`competitions/junior-crypt-2026/.token`** — **gitignored (`competitions/*/.token`), HARD RULE #3 (never committed); deliberately NOT written into this README.** Read it inline, e.g. `--token "$(cat competitions/junior-crypt-2026/.token)"`.
- **Intake path (custom platform):** since there is no CTFd/rCTF adapter, first intake is via the operator's **authenticated browser session** — read challenge descriptions + download handouts through navigation (intake is permitted; HARD RULE #1.1 no-attack stands). Once the SPA's board/challenge API endpoints are observed (DevTools → Network at open), a thin manual `manifest.json` can drive `platform-adapter sync --kind manual` if worth it; otherwise intake by hand into `_inbox/`.
- **Architecture (website internals + hand-in mechanism):** **intentionally NOT documented** — the closed SPA can't be figured out pre-open and the operator deprioritised it. Fill in only what's directly observable once the board is live; do not reverse-engineer the platform (that would brush HARD RULE #1.1).

> **Operator config (2026-07-10): all automation toggles ON except `hand_in`.** Full automated pipeline — intake, flag submission + verdict read, board polling, crowd-signal, submission writeups — **subject to the platform being a custom app** (the auto-pipeline's CTFd/rCTF adapters may not apply until the API is learned; fall back to manual/browser intake). HARD RULE #1.1 (no platform attacks) remains inviolable regardless of toggles.

## Automation rule (download_automation)
**`download_automation: on`** — *(auto-pull descriptions + handouts once an intake path exists; until the custom API is known, this is the operator's authenticated browser session, not `platform-adapter sync`.)*

## Flag submission (flag_submission)
**`flag_submission: auto`** — *(agents self-verify via the `verify_flag` nonce gate, then submit + read the platform verdict — once the submit endpoint is known.)*

> Agents may submit a self-verified flag and read the platform's accept/reject verdict.
> **Never relaxes HARD RULE #1.1** (no attacks on the platform — inviolable, hook-enforced).

## Board polling + auto-solve (auto_poll / auto_submit)
**`auto_poll: on`** · **`auto_submit: on`** — *(the L9b coordinator may poll the board and dispatch/submit once the custom board/submit endpoints are wired; no-op until then.)*

## Crowd-signal tier oracle (crowd_signal)
**`crowd_signal: on`** — *(best-effort read-only scoreboard solve-count oracle enriches tiering, if the board exposes solve counts.)*

## Submission writeups (submission_writeup)
**`submission_writeup: on`** — *(produce the Submission Writeup ticket on every verified solve, alongside the always-produced Archive Writeup.)*

## Hand-in ZIP (hand_in)
**`hand_in: off`** — *(operator's choice — no organiser hand-in ZIP packaged for this event; the hand-in mechanism is also unknown/undocumented per **Access**. Submission Writeups are still produced.)*

## Notes
- Nested Codex challenge-folder guidance lives in `challenges/AGENTS.md` (mirror of `.claude/rules/challenges.md`).
- **Comp-morning TODO (first live session):** confirm dates/window · read the rules + flag format · log in and capture the auth token into `.token` · observe the SPA's board/challenge/submit endpoints in DevTools · decide manual-manifest vs by-hand intake · read the board into `STATUS.md`.
- **Ban-guard host check (comp-morning, safety):** the platform-attack guard (`.claude/hooks/platform-hosts.txt` + `.codex/` twin) currently lists only a concluded comp's host and **fails open silently on a stale list** (see `docs/ISSUES.md` #13 (ban-guard stale-host fail-open)). At comp-open, determine whether the GRODNO::CTF **scoreboard** host is DIFFERENT from where challenges are served: if different, add the scoreboard FQDN to BOTH host files; if challenges share `ctf-spcs.mf.grsu.by` (likely — single custom SPA), do **NOT** add it (it would block your own challenge tooling). Either way HARD RULE #1.1 stands by operator discipline.
- **Reduced-prep scope (operator-directed 2026-07-10):** platform architecture + hand-in mechanism intentionally left TBD; the workspace-wide lineage note in `CLAUDE.md`/`CONTEXT.md` is NOT updated (deferred — not required to operate).
