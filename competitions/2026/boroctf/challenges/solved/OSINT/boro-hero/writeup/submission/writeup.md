# Boro Hero — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{bruce_springsteen}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Three anchors in the clue uniquely identify the answer: (1) Freehold High School alumnus,
(2) skipped graduation, (3) best-selling artist. Web search on "Freehold High School famous
alumni" surfaces Bruce Springsteen (class of 1967) immediately; the graduation-skip anecdote
(he spent graduation day in NYC) and his record sales (~150 M) confirm the match. Apply the
flag format `boroCTF{first_last}` → `boroCTF{bruce_springsteen}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1 M context). Time: ~2 min (single attempt, no dead ends).

## 4. Steering / particular prompts

Decomposed the clue into three independent anchors, searched the most restrictive one
(graduation-skip) first to filter false positives, then cross-checked best-selling artist
status. All three anchors converged on Springsteen without ambiguity.
