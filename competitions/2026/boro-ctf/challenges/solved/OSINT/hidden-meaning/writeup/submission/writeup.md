# Hidden Meaning — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{pumped_up_kicks}`

## 1. Solve script

Manual solve — no script. See `writeup/submission/solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge gives three clues: song released ~10-15 years ago, "SUPER dark message," and something about running. "Pumped Up Kicks" by Foster the People (2010/2011) matches all three: the upbeat indie-pop hit hides a gun-violence fantasy in its lyrics, and the chorus hook is literally "you'd better run, better run, outrun my gun." Lowercased, spaces-to-underscores → `pumped_up_kicks`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 min.

## 4. Steering / particular prompts (chain of thought)

Parsed all three clues simultaneously (era, dark message, running motif), matched against the well-known "cheerful melody / disturbing lyrics" song archetype. "Running" in the chorus was the decisive constraint; confirmed via Wikipedia and SongFacts before committing.
