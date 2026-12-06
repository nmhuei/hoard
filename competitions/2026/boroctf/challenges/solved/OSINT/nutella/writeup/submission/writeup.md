# Nutella — OSINT — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Brian_Bergen_hazelnut}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The title "Nutella" encodes the nut: Nutella = hazelnut. Searched for a 2026 US state-nut hazelnut bill — found NJ Assembly A3392, designating hazelnut the NJ State Nut, advanced ~2026-06-11 (matching the CTF window). NJ Assembly GOP mocked it on the floor ("NutCon 2026"); Assemblyman Brian Bergen (R-26) was the loudest critic, calling it "moronic." Flag assembled from the example structure `{First_Last_nut}`: `boroCTF{Brian_Bergen_hazelnut}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Two attempts; ~20–30 min total (first attempt guessed wrong legislator/state; second pinned NJ + Bergen).

## 4. Steering / particular prompts

"Decode the title as a product reference first (Nutella → hazelnut), then search for a 2026 state-nut bill matching the comp's June timing. For the 'unhappy person' token, look for the legislator whose floor quotes dominate press coverage, not just any opponent."
