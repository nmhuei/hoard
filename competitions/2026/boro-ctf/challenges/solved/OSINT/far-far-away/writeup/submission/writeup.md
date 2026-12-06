# Far Far Away — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Phoenix}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

"Viking 1" and "Viking 2" are the two NASA Mars landers (Chryse Planitia ~22°N, Utopia Planitia ~48°N). The "third point of the triangle" must be another named Mars lander. Pathfinder (~19°N) is nearly collinear with Viking 1 and produces a degenerate (flat) triangle. Phoenix (~68°N, polar north) is widely separated from both Vikings, forming a well-spread "nice" triangle. The title "Far Far Away" reinforces the far-north polar landing. Flag: `boroCTF{Phoenix}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts, ~10 min total.

## 4. Steering / particular prompts (chain of thought)

First attempt identified the Viking landers correctly but couldn't verify the third vertex without a live map — flagged for operator follow-up. Second attempt applied geometric reasoning directly: enumerated all named Mars landers, checked latitude separation for triangle quality, eliminated Pathfinder as near-degenerate, and confirmed Phoenix as the only well-spread candidate. The title hint "Far Far Away" (far-north polar region) clinched it.
