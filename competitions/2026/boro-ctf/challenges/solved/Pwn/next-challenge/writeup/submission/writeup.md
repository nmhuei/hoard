# Next Challenge — Pwn — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{0nLinE_C@ts*}`

## 1. Solve script

`solve/solve.py` — connects via raw Python socket, sends `flag\n` then `y\n` to confirm, and regexes the flag from the response.

## 2. TL;DR — vuln + how to solve (≤100 words)

No binary handout — pure remote service. The description misdirects toward `man nc`; the actual solve is menu enumeration. The service presents two options (`cheese` / `flag`). Selecting `flag` triggers a confirmation prompt ("Are you SURE?"); answering `y` returns the flag. The `cheese` path is a troll. Used a raw Python socket with a recv loop to avoid `nc` buffering issues. No exploitation required — just navigate the menu correctly.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~5 min.

## 4. Steering / particular prompts (chain of thought)

"No handout — explore all menu branches on the remote service before doing anything else." The key step was ignoring the discouraging confirmation prompt and answering `y`. Noted that host `nc` buffered oddly so switched to a raw Python socket with a timed recv loop.
