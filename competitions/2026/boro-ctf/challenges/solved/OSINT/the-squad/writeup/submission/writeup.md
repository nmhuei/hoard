# The Squad — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{KyteBytes}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Looked up the boroCTF 2026 CTFtime event page (event #3309). The "Event organizers" field lists the team **KyteBytes** (team #424457), confirmed on the CTFtime team page. The flag is the canonical team name wrapped in the flag format: `boroCTF{KyteBytes}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

"Check CTFtime first for organiser metadata — the event organizer field gives the canonical team name with correct casing." One hop: event page → organiser link → team name.
