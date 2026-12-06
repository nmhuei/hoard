# Beyond the Homepage — web — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{d3v3l0peR_t001s}`

## 1. Solve script

`solve/solve.sh` — single `curl` command that fetches the homepage and greps for the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The flag was embedded in an HTML comment in the `<head>` of the homepage: `<!--boroCTF{d3v3l0peR_t001s}-->`. Browsers render the DOM and hide comments from the visible page, but the raw source exposes them instantly. `curl -s https://6ox3t3alzl51.boroctf.com/ | grep -o 'boroCTF{[^}]*}'` returns the flag in one shot. No exploitation needed — purely View Page Source.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

Description "There's more to what you see" and hint about developer tools pointed immediately to View Page Source. First move: `curl` the homepage and search for the flag format in the raw HTML — found it in an HTML comment in `<head>`.
