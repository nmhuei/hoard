# Geopro 5 — Geosint — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Oman}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The image is a Google Street View panorama of an automotive repair strip. Key signals: Arabic+English bilingual signs, flat arid terrain, bare rocky mountains on the horizon matching Oman's Al Hajar range, and informal blockwork architecture typical of Omani roadside commercial zones. Crops of the signage and mountain silhouette ruled out UAE and Saudi Arabia. All clues converge on northern Oman. Submitted `boroCTF{Oman}` — correct.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (single attempt, image analysis + crops).

## 4. Steering / particular prompts (chain of thought)

Crop-and-isolate approach: extracted sign text, mountain silhouette, and architectural details as separate crops to examine each signal independently before converging on a country. Prioritised ruling out the nearest competitors (UAE, Saudi Arabia) using the mountain profile and signboard aesthetic before committing the answer with the 5-guess limit in mind.
