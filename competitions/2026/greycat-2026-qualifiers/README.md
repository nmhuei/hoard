# Grey Cat 2026 Qualifiers

- **Dates:** **Sat 30 May 2026 10:00 → Sun 31 May 2026 10:00 (GMT+8)** — concluded; archived reference event.
- **Platform:** CTFd (`ctfd.nusgreyhats.org`).
- **Flag format:** `grey{...}`.
- **Categories:** organiser-defined (NUS Greyhats): **Ai, Crypto, Ezpz, Forensics, Misc, Pwn, Rev, Web**.
- **Board:** [`STATUS.md`](STATUS.md).
- **Role:** the concluded **reference event** in the lineage (Quals → BoroCTF training run → SekaiCTF 2026 → Grey Cat 2026 Finals → No Hack No CTF 2026). Archived for format/provenance reference; 35 challenges, 34 solved.

## Automation rule (download_automation)
**`download_automation: on`**  — *(default, per HARD RULE #1 / ADR-0004: intake — reading descriptions + downloading handouts — is permitted. Flag submission is a separate toggle below.)*

> Event concluded — declaration retained for format uniformity; no live intake.

## Flag submission (flag_submission)
**`flag_submission: human-only`**  — *(default, per HARD RULE #1.3: self-verify → operator submits.)*

> Default **`human-only`**: agents self-verify a flag and hand it to the operator, who submits it. (Event
> concluded — retained for format uniformity; no live submission.) **Never relaxes HARD RULE #1.1.**

## Submission writeups (submission_writeup)
**`submission_writeup: on`**  — *(default, per ADR: Archive Writeup is ALWAYS produced; the Submission Writeup is per-event.)*

> `on` = this event collects organiser writeups, so the `writeup` agent produces the **Submission Writeup**
> on every verified solve. The **Archive Writeup is ALWAYS produced regardless** of this toggle.

## Hand-in ZIP (hand_in)
**`hand_in: on`**  — *(real organiser event — NUS Greyhats collects writeups; the hand-in ZIP is built for the quals.)*

> **`on`** for the quals: a real organiser hand-in is intended, so `procrastinators-greycat-2026-qualifiers-writeup.zip`
> is built on demand via `toolkit/package-submissions.sh greycat-2026-qualifiers` (WORKFLOW §9). The ZIP is
> ephemeral (gitignored, built in the same breath as handing it over). Independent of `submission_writeup`.

## Notes
- Concluded — archived reference event; nested Codex guidance in `challenges/AGENTS.md`.
