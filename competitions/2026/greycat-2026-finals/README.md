# Grey Cat 2026 Finals

- **Dates:** **Sat 27 Jun 2026 10:00 → Sun 28 Jun 2026 10:00 (GMT+8)** — **concluded; backsolve wrapped up + archived 2026-07-01 (19 solved · 13 stuck)** (event ran concurrently with SekaiCTF 2026).
- **Platform:** CTFd (`ctfd.nusgreyhats.org`) — same as the Qualifiers.
- **Flag format:** `grey{...}`.
- flag_format: grey\{.*\}
- **Categories:** organiser-defined (NUS Greyhats), from the live board: **Ai, Crypto, Feedback, Forensics, Hardware, KOTH, Misc, Pwn, Rev, Web**.
- **Board:** [`STATUS.md`](STATUS.md).
- **Role:** the Finals in the lineage (Quals → BoroCTF training run → SekaiCTF 2026 → **Grey Cat 2026 Finals** → No Hack No CTF 2026) — **concluded; backsolve wrapped up + archived 2026-07-01 (19 solved · 13 stuck)**. The currently-live event is now **No Hack No CTF 2026** (`competitions/nhnc-2026/`).

> **Operator config (2026-06-29): backsolve mode — all automation toggles ON.** The backsolve is now **wrapped up + archived (2026-07-01): 19 solved · 13 stuck**; the whole board was worked with the full automated pipeline (intake, flag submission + verdict read, polling, crowd-signal, writeups, hand-in). **Hardware** and some **Misc** challenges needed physical hardware we don't have — intaken but unsolved. HARD RULE #1.1 (no platform attacks) remains inviolable regardless of toggles.

## Automation rule (download_automation)
**`download_automation: on`**  — *(backsolve: the `intake` skill / `platform-adapter sync` auto-pulls descriptions + handouts from the CTFd API.)*

> Backsolving the whole board — automated platform intake is enabled.

## Flag submission (flag_submission)
**`flag_submission: auto`**  — *(agents self-verify via the `verify_flag` nonce gate, then submit + read the platform verdict.)*

> Backsolve relaxation: agents may submit a self-verified flag and read CTFd's accept/reject verdict.
> **Never relaxes HARD RULE #1.1** (no attacks on the platform — inviolable, hook-enforced).

## Board polling + auto-solve (auto_poll / auto_submit)
**`auto_poll: on`** · **`auto_submit: on`**  — *(backsolve: the L9b coordinator may poll the board and dispatch/submit.)*

> Automated board polling + submission enabled for the backsolve run.

## Crowd-signal tier oracle (crowd_signal)
**`crowd_signal: on`**  — *(best-effort read-only scoreboard solve-count oracle enriches tiering.)*

> Tiering uses the deterministic extractor (static prior; re-tiered from the Sweep's real outcomes, ADR-0033), enriched by the scoreboard solve-count oracle.

## Submission writeups (submission_writeup)
**`submission_writeup: on`**  — *(this event collects organiser writeups.)*

> `on` = the `writeup` agent produces the **Submission Writeup** ticket on every verified solve
> (alongside the always-produced Archive Writeup). These tickets feed the hand-in ZIP below.

## Hand-in ZIP (hand_in)
**`hand_in: off`**  — *(backsolve: no organiser hand-in ZIP — the event has ended; Submission Writeups are still produced but not packaged into a hand-in archive.)*

> `procrastinators-greycat-2026-finals-writeup.zip` is built on demand via
> `toolkit/package-submissions.sh greycat-2026-finals` (WORKFLOW §9), in the same breath as handing it
> over. The ZIP is ephemeral (gitignored). Independent of `submission_writeup` (which produces the
> tickets this packages).

## Notes
- Nested Codex challenge-folder guidance lives in `challenges/AGENTS.md` (mirror of `.claude/rules/challenges.md`).
- **Ran concurrently with SekaiCTF 2026** (`competitions/sekaictf-2026/`); both concluded — this one's backsolve wrapped up + archived 2026-07-01.
