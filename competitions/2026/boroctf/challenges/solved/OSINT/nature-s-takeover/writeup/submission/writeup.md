# Nature's Takeover — OSINT — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{ss_ayrfield}`

## 1. Solve script

No script — pure visual identification challenge. No code was needed or used.

## 2. TL;DR — vuln + how to solve (≤100 words)

The image is an aerial crop of the **SS Ayrfield** ("the Floating Forest") — a 1911 steel collier abandoned in Homebush Bay, Sydney, in 1972, whose hull has been fully colonised by mangroves. Identified by recognising the structural cues: steel hull ribs/bulkheads, mangrove canopy growing inside the hull, tidal estuary water. Web search for "ship mangroves aerial" or "floating forest ship" confirms the SS Ayrfield immediately. Flag formatted as lowercase with underscores per the example: `ss_ayrfield`.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~5 min (single attempt, visual ID + web search confirmation).

## 4. Steering / particular prompts (chain of thought)

No special prompts — the model identified the structural category (ship hull), vegetation type (mangroves), and environment (tidal estuary) directly from the aerial image, then searched for confirmation. The challenge title "You can't beat nature" reinforced the nature-reclaiming-industry angle and validated the identification direction.
