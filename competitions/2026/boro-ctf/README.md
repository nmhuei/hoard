# BoroCTF 2026

- **Dates:** **Sat 13 Jun 2026 04:00 → Tue 16 Jun 2026 11:59 (GMT+8)** (Fri 12 Jun 20:00 UTC → Tue 16 Jun 03:59 UTC). ✅ confirmed via CTFtime event #3309 (~3d 8h). **Our training run concluded early on 2026-06-15** — operator ended participation (it was a dry run); the event itself runs to 16 Jun.
- **Platform:** **CTFd** ✅ confirmed (2026-06-15) — `https://boroctf.com/`, standard `/api/v1/challenges` + `/themes/core/static/`. Challenge list + file routes are publicly readable (host `curl` returns 200; the earlier 403 headless gate is no longer active). Intake done via the CTFd API through the operator's session.
- **Format:** Jeopardy-style, **online**. Open to all; only high-school students are prize-eligible. Organiser **KyteBytes** (first-time organiser, CTFtime weight **0.00** — expect a small, beginner/student-friendly event). Region: NJ, USA.
- **Flag format:** `boroCTF{...}` — confirmed (shown in the site notifications).
- **Categories:** organiser-defined, taken **verbatim from CTFd** (mixed casing is the platform's own): **OSINT** (17) · **Forensics** (15) · **Crypto** (13) · **Misc** (11) · **web** (9, lowercase) · **Pwn** (9) · **Rev** (9) · **Geosint** (7) = **90 scored**. (The CTFtime listing guessed "Networking/Cryptography/Reverse Engineering/Web" — the live platform differs; **Geosint** + **OSINT** are new vs Grey Cat.) Solving discipline still maps to the existing roster (`misc`/`forensics`/`web`/etc. as content dictates; discipline ≠ category, see `CONTEXT.md`). A 0-pt "Join the Discord" freebie (category *Getting Started*, no flag) was **not** imported.
- **Board:** [`STATUS.md`](STATUS.md).
- **Role:** the **training run** (D1) — the first event after the post-quals audit, to test whether the reworked workspace holds up. **Concluded 2026-06-15: 88 solved · 26 stuck of 114 imported** (the 0-pt "Join the Discord" freebie was not imported); all 88 solves reconciled against the live CTFd (`solved_by_me`). Grey Cat 2026 **Finals** is the real target after this.

> Training run concluded (operator ended participation early — dry run). Unsolved challenges are `stuck` with the *why* in each README. **No organiser hand-in ZIP** — `hand_in: off` (training run, no recipient; see below). No live intake.

## Automation rule (download_automation)
**`download_automation: on`**  — *(default, per HARD RULE #1 / ADR-0004: intake — reading descriptions + downloading handouts — is permitted. Flag submission is a separate toggle below.)*

> ✅ **Confirmed by operator (2026-06-15): AI/automation is allowed.** Intake (reading descriptions +
> downloading handouts) runs via the operator's authenticated browser/API session. (The official site
> 403s headless fetches but loads in a real browser, and the CTFd API + file routes are publicly
> readable — intake reads it through the operator's session.) **Attacking the platform stays forbidden
> regardless — HARD RULE #1.1, inviolable.** Flag submission for *this* comp is governed by the
> `flag_submission` toggle below.

## Submission writeups (submission_writeup)
**`submission_writeup: on`**  — *(default, per ADR: Archive Writeup is ALWAYS produced; the Submission Writeup is per-event.)*

> `on` = this event collects organiser writeups, so the `writeup` agent produces the **Submission Writeup**
> on every verified solve. The **Archive Writeup is ALWAYS produced regardless** of this toggle.

## Flag submission (flag_submission)
**`flag_submission: human-only`**  — *(default. Set to `human-only` for the 2026-07-02 re-sweep machinery test.)*

> **BoroCTF is closed/concluded — this re-sweep is a controlled machinery test, not a live push for
> points.** Set back to `human-only` for the 2026-07-02 re-sweep: found candidate flags **park in
> `pending_human`** (status stays `solving`, `meta.yml flag` set) **awaiting operator confirm/reject**
> — no agent auto-submits to the concluded platform. This reverts the 2026-06-15 `auto` relaxation for
> the duration of this test.
>
> **Still inviolable (HARD RULE #1.1, NOT relaxed):** no attacks on the platform — no exploitation /
> auth-bypass / DoS / vuln-scan / brute-force of `boroctf.com`, and no messaging the organisers.
> Auto-submission is the *only* relaxation; it does not extend to Grey Cat Finals (which stays
> `human-only` by default).

## Hand-in ZIP (hand_in)
**`hand_in: off`**  — *(training / dry run — KyteBytes is not a real organiser hand-in for us; no recipient.)*

> **`off`** for BoroCTF: it was a training run (operator ended participation early), so **no organiser
> hand-in ZIP is built** at close. The `submission_writeup: on` toggle above still applies — every solved
> challenge carries its Submission Writeup *ticket* — but those are not packaged for a real organiser.
> (Building `procrastinators-boroctf-writeup.zip` here would be a ZIP with no recipient — the bug `hand_in` prevents.)

## Notes
- Category-first `challenges/<Category>/<slug>/` (created on intake). Nested Codex guidance in `challenges/AGENTS.md`.
- Team size limit: unverified (not on CTFtime). Registration: "sign in + register a team to mark interest."
