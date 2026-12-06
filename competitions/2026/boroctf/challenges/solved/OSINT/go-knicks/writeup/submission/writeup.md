# Go Knicks! — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Edward_Marvin_Cooper_6'8"_Diedrich_Utah}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Four independent Knicks-history pivots resolved from web/archive sources: (1) "Dancing Harry" (the whammy man who followed Earl Monroe to NY in 1971) = legal name **Edward Marvin Cooper**; (2) the 1946 inaugural BAA game (Knicks at Toronto Huskies) offered free admission to fans taller than 6'8" (George Nostrand); (3) Washington Irving's 1809 fictional author pseudonym = **Diedrich** Knickerbocker; (4) first non-white NBA draftee Wat Misaka attended the **University of Utah**. Concatenated into the example template format.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min.

## 4. Steering / particular prompts (chain of thought)

Each sub-question treated as an independent OSINT pivot: resolve the colloquial form (nickname/event description) to the primary source, then extract the exact field requested. Cross-checked the three-part legal name against newspaper caption sources; confirmed the height threshold from the specific Huskies promotion (tallest player = Nostrand, 6'8"), not a general policy.
