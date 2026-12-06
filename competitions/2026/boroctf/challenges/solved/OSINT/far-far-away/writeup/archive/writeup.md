# Far Far Away · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Phoenix}`

## Challenge

> Vikings 1 and 2 form a nice triangle with the third point of the triangle. No, the third point isn't called Viking 3. What is the name of the third point of the triangle?

No handout, no remote service — pure riddle/OSINT. Challenge title "Far Far Away" is a deliberate hint (Shrek's far-away kingdom; more relevantly, "very far from Earth" — space).

## Recon

The challenge hinges on two real-world objects **literally named "Viking 1" and "Viking 2"** forming a geometric triangle with a third differently-named object. The title and the parenthetical "not called Viking 3" narrows the search space significantly.

Initial candidate angles explored:

| Candidate | Problem |
|---|---|
| North Sea oil/gas fields Viking A/B | No clean "Viking 1"/"Viking 2" pair |
| Waterford Viking Triangle (museums) | Literal triangle but not "1"/"2"-labeled |
| Ski lifts / coasters named Viking | No numbered pair |
| **NASA Viking 1 & 2 Mars landers** | Exact match — officially designated Viking 1 and Viking 2 |

The NASA Mars landers lock in immediately: **Viking 1** landed at Chryse Planitia (~22°N, 48°W) in 1976, and **Viking 2** landed at Utopia Planitia (~48°N, 226°W) in 1976. Two real objects, numbered exactly as the prompt says.

## Vulnerability / Key Insight

This is a **geospatial riddle** combining domain knowledge (NASA Mars lander naming) with geometric reasoning. The key technique:

1. **Name disambiguation first** — "Viking 1" and "Viking 2" are famous enough that the NASA landers are the canonical numbered pair. Everything else (oil fields, rides) either lacks the `1/2` suffix or is less well-known.

2. **"Nice triangle" = well-separated, non-degenerate** — three points form a "nice" (equilateral-ish or at least well-spread) triangle only if they are widely separated and not nearly collinear. On Mars, both Viking sites are mid-latitude; a third lander must be far-separated in latitude/longitude to make a proper triangle.

3. **Enumerate named Mars landers** — the other candidates are:
   - **Pathfinder / Carl Sagan Memorial Station** (Ares Vallis, ~19°N) — sits very close in latitude to Viking 1 (~22°N), producing a near-degenerate triangle (flat, elongated).
   - **Spirit** (Gusev Crater, ~15°S) / **Opportunity** (Meridiani Planum, ~2°S) — both in the southern hemisphere, but the triangle geometry with the two Vikings is poor.
   - **Curiosity** (Gale Crater, ~5°S) / **Perseverance** (Jezero, ~18°N) — reasonable but not "nice."
   - **Phoenix** (north polar region, ~68°N, 234°W) — at ~68°N, it is dramatically far north of both Vikings (22°N and 48°N), and its longitude places it well off the Viking 1–Viking 2 line. This forms a **clearly non-degenerate, well-spread triangle**.

The phrase "nice triangle" + the title "Far Far Away" (far north, far from Earth) together point to Phoenix — the lander that reached the Martian polar north, far removed from both Viking sites.

## Exploitation / Solution Path

This is a reasoning solve — no script, no tool invocation beyond domain recall.

**Step 1 — Identify Viking 1 and Viking 2.**
NASA's Viking program: two Mars landers, literally designated Viking 1 (1976, Chryse Planitia, ~22°N) and Viking 2 (1976, Utopia Planitia, ~48°N).

**Step 2 — Enumerate other Mars landers (the "third point").**
The prompt says the third point is not "Viking 3" — so it must be a differently-named Mars surface mission:
Pathfinder, Spirit, Opportunity, Phoenix, Curiosity, Perseverance, InSight.

**Step 3 — Test geometric quality for each candidate.**

Approximate Mars positions (areocentric latitude, longitude):

| Lander | Lat | Lon |
|---|---|---|
| Viking 1 | 22°N | 312°E |
| Viking 2 | 48°N | 134°E |
| Pathfinder | 19°N | 326°E | ← nearly collinear with Viking 1 (degenerate) |
| Phoenix | **68°N** | **234°E** | ← far separated from both |

Pathfinder is nearly collinear with Viking 1 (same latitude band, similar longitude) — triangle is flat/degenerate.

Phoenix at 68°N sits well above both Vikings and at a longitude between them — forming a proper, well-spread ("nice") triangle.

**Step 4 — Confirm the title hint.**
"Far Far Away" = Phoenix reached the **far-north polar region** of Mars — literally the farthest from Earth-like habitable zones among Mars landers. The flavor reinforces the answer.

**Step 5 — Submit.**
`boroCTF{Phoenix}` — accepted correct.

## Flag & Lesson

```
boroCTF{Phoenix}
```

**Why it worked:** "Nice triangle" is a geometric discriminator. Pathfinder (the intuitive first guess) fails because it nearly collapses with Viking 1. Phoenix succeeds because it is the only well-known named Mars lander at high northern latitude (~68°N), forming a genuinely spread-out triangle with the two Viking sites at 22°N and 48°N. The title "Far Far Away" was a direct pointer to the polar north.

**General lesson:** In OSINT riddles that describe a geometric relationship between named real-world objects, always test the geometry quantitatively — "nice triangle" excludes near-collinear arrangements, which rules out intuitively attractive candidates. Enumerate all members of the named set and evaluate the constraint for each.
