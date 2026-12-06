# Oops... — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{channel_file_291}`

## 1. Solve script

Manual solve — no script. See `writeup/submission/solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Current-events OSINT trivia. "~2 years ago" (2024) + "disrupted millions of systems at unprecedented scale" uniquely identifies the CrowdStrike Falcon sensor outage of 19 July 2024. The root cause was a malformed update to **Channel File 291** (`C-00000291*.sys`), a content-configuration file for behavioural detections. CrowdStrike's own public RCA names it explicitly. Applying the flag-format template (`file_name_67` → lowercase + underscores + number) gives `channel_file_291`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

Parsed the temporal signal ("~2 years ago" relative to 2026 = 2024) and scale signal ("millions of systems", "unprecedented") to pin the CrowdStrike July 2024 BSOD outage. Looked up the specific file name from CrowdStrike's RCA blog post to confirm "Channel File 291". Applied the flag format convention directly.
