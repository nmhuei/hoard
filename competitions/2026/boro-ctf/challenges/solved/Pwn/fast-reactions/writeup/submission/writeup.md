# Fast Reactions — Pwn — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Hum@n1y_im7o5s!ble}`

## 1. Solve script

`solve/solve.py` — connects to the remote, parses the randomised hex count from the banner, and immediately sends exactly that many bytes plus a newline.

## 2. TL;DR — vuln + how to solve (≤100 words)

The service prints `Please enter 0x<N> characters!` with a random N and expects the response before a human-impossible deadline. Parse the hex count from the banner with a regex, then `send(b"A" * n + b"\n")` in one call. Key gotcha: the server does a line-oriented read — omitting the trailing newline leaves it blocking with no output, which looks like a missed deadline. One script round-trip wins the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, under 5 min.

## 4. Steering / particular prompts (chain of thought)

Recognised the "monkeytype WPM" hint as a reaction/timing gate, not memory corruption. Connected manually first to see the banner format, then scripted: regex the hex N, send N bytes + newline immediately. Observed that sending N bytes without `\n` caused silent blocking — added the newline and got the flag on the next run.
