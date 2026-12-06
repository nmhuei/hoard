# boro-senpai 1 — web — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{3l_psY_c0ngR00!}`

## 1. Solve script
`solve/attempt-claude-01/solve.sh` (also copied to `writeup/submission/solve/solve.sh`) — one
`curl` to the profile URL, `grep` for the flag pattern.

## 2. TL;DR — vuln + how to solve (≤100 words)
The app is a fictional imageboard. Browsing the `/sg/` board reveals a named poster,
`KuriGohanandKamehameha`, whose physics expertise and tsundere tone identify her as Kurisu.
The app exposes unauthenticated profile pages at `/profile/<username>`. Fetching
`/profile/KuriGohanandKamehameha` returns a profile card whose Bio and Flag fields contain
the flag. Classic IDOR / username enumeration via public posts → unguarded profile endpoint.

## 3. Model used + how long it took
Model: Claude Sonnet 4.6. Time: ~5 min (single attempt, no dead ends).

## 4. Steering / particular prompts (chain of thought)
Triage identified this as T1 username-enumeration. Approach: browse the board to collect named
posters, identify the one matching the challenge description (neuroscience prodigy, embarrassing
handle), then `curl /profile/<handle>` and grep the flag pattern. No authentication required.
