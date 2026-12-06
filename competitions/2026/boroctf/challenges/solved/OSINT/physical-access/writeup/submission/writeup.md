# Physical Access >> — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{sethc.exe}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Classic Windows physical-access bypass: at the lock screen, Windows runs accessibility helpers (`sethc.exe` / `utilman.exe`) as SYSTEM before any login. An attacker with a live USB can mount the drive and replace either file with `cmd.exe`, gaining a SYSTEM shell at the login screen via Shift×5 or Win+U. The challenge asks for one of the two exploitable filenames. Knowing the Sticky Keys / Utilman backdoor technique immediately gives the answer: `sethc.exe`.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~2 min (T0 knowledge-recall, no tooling needed).

## 4. Steering / particular prompts (chain of thought)

"Locked out + physical access + Windows + two files" → Sticky Keys / Utilman backdoor. Flag format `boroCTF{explorer.exe}` confirms bare `.exe` filename. Submitted `boroCTF{sethc.exe}`.
