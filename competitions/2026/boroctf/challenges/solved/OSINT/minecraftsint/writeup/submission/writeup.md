# Minecraftsint — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{minecraft_snowy_slopes}`

## 1. Solve script

Manual visual analysis — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout is a Minecraft screenshot of a cold biome. Identified by systematic elimination: steep snowy slopes with no trees and powder snow pockets rules out Grove/Taiga (need trees), Snowy Plains (flat), Ice Spikes (blue columns), Jagged/Frozen Peaks (wrong silhouette). Only Snowy Slopes matches — confirmed by the Stray skeleton mob (cold-biome exclusive). Biome name "Snowy Slopes" → underscores → flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~5 min (single attempt).

## 4. Steering / particular prompts (chain of thought)

Enumerated all cold/snowy Minecraft biomes, then applied hard visual discriminators top-down (terrain shape → tree presence → special blocks → mob spawns). Noted 3-attempt cap so ranked backup candidates (Grove, Jagged Peaks) before committing to Snowy Slopes.
