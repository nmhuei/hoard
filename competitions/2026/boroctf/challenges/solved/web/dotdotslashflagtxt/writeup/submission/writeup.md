# dotdotslashflagtxt — web — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{p@th_Tr@v3rs@L_r0Ck5!}`

## 1. Solve script

`solve/solve.sh` — single `curl` that sends `?file=../flag.txt` and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The `/view?file=` endpoint joins the query parameter directly to a `docs/` base directory with no
`..` sanitisation. Sending `?file=../flag.txt` escapes the base and reads `flag.txt` one level up.
One `curl` request is all it takes. URL-encoding (`..%2F`) and absolute paths (`/etc/passwd`) also
work, confirming no filtering at all.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~2 min (single attempt, flag on first try).

## 4. Steering / particular prompts

Challenge title is the hint: `../flag.txt` is literally the payload. Probed `?file=../flag.txt`
first; verified with the URL-encoded variant and `/etc/passwd` to confirm absence of filtering.
