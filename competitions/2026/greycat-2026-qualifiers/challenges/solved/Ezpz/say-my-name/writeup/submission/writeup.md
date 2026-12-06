# Say My Name — Ezpz — 444 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Name:** Say My Name · **Category:** Ezpz · **Points:** 444 · **Flag:** `grey{bibble}`

## 1. Solve script
See `solve/solve.sh` (curated). OSINT — no exploit code: the script documents the
two commands that pull the official Telegram promo video and extract frames; the
flag is read off the final title card. (Large frame image left in the working
`solve/` — not ported here.)

## 2. TL;DR — vuln + how to solve (≤100 words)
Pure OSINT: find the new alien mascot's name from GreyCTF 2026 branding. Static
logo assets (`greyctf2026-logo-transparent.svg/.png`, site `logo.png`) only held
generic Inkscape metadata and named nothing. The prompt's hint — the face appears
"all over GreyCTF 2026" — pointed to promotional media, not the static files. The
official NUS Greyhats Telegram post `t.me/nusgreyhats/415` is a 31s promo video;
extracting frames (1 fps) shows the final title card "Stand Ready For My Arrival"
with the mascot named **BIBBLE**. Prompt says lowercase → `grey{bibble}`.

## 3. Model used + how long it took
Model: GPT-5 (codex). Time: ~54 min wall-clock (ATTEMPTS 11:56 → 12:50), spread
across five rejected candidates before the Telegram-video source landed it.

## 4. Steering / particular prompts (chain of thought)
The miss was over-anchoring on cleverness: early candidates chased a "smart alien"
pun (Ben 10 Grey Matter → `greymatter`, `grey_matter`), a cached author attribution
(`eri`), and the generic mascot (`greycat`) — all rejected. The unlock was taking
the prompt literally: "his face can be found all over GreyCTF 2026" means the live
event branding, so search promotional media, not just the static logo file's
metadata. That redirected to the official Telegram announcement video, whose closing
frames literally spell the name. Lesson: for mascot OSINT, check asset metadata but
treat promo media as the source of truth when the prompt says the face is everywhere.
