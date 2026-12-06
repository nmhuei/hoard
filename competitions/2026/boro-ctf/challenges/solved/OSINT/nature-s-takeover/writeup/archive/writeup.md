# Nature's Takeover · OSINT · 100 pts

> **Archive Writeup** — detailed, educational record (Markdown only; no `.tex`/`.pdf`, ADR-0003).
> Audience: future-operator / teammates / portfolio.

**Flag:** `boroCTF{ss_ayrfield}`

## Challenge

> "You can't beat nature. What is this?"

No connection info — handout only. One image file: `nature.png`.

## Recon

`nature.png` is a 250×884 PNG (tall, narrow crop) — an **overhead/aerial photograph** showing:

- A rusted steel structure seen from directly above, spanning most of the frame
- The interior of the structure is filled with dense green tree canopy — mangroves growing from within
- Murky green-brown water visible on the sides
- Steel hull visible at top (bow), showing internal compartment ribs
- Bottom of frame tapers to the opposite end of the hull

No EXIF metadata or PNG text chunks with location clues — the PNG is clean. The solve is pure visual object identification.

## Vulnerability / key insight

**OSINT technique: landmark/object identification via visual recognition + web search confirmation.**

The key insight is recognising this as a **ship wreck colonised by vegetation** rather than a building, island, or art installation. The structural cues are:

- **Riveted/welded steel panels** visible at the hull edges — industrial construction, not concrete or wood
- **Hull shape** — the long, narrow, tapered form ending in a point at one end matches a steel-hulled ship's bow or stern
- **Interior compartmentalisation** — the ribs visible at the "top" crop are ship frames/bulkheads
- **Mangroves specifically** — mangroves grow in brackish tidal water; this is not a forest growing in soil but trees rooted in silt *inside* a ship hull sitting in tidal water

Once you identify "abandoned ship + mangroves in tidal water", the specific image is highly distinctive and has wide media coverage. The phrase "floating forest" is the colloquial name for this landmark. Searching either "ship mangroves aerial" or "floating forest ship" immediately surfaces the SS Ayrfield.

**General lesson:** for OSINT image challenges, identify the *structural category* of what you are looking at first (ship vs building vs terrain), then identify distinctive features that narrow to a unique object. Aerial/overhead crops are intentionally disorienting — reorient by tracing outlines.

## Exploitation

There is no script — this is a pure visual identification challenge.

**Step 1 — Identify the structural category.**
The image is overhead. The long narrow frame with tapering ends and internal ribbing = a ship. The green interior = vegetation growing inside. The surrounding water is tidal (green, murky, not open sea).

**Step 2 — Identify the vegetation.**
The trees growing from the hull are mangroves (recognisable by their arched root structures and characteristic leaf canopy shape). Mangroves = brackish/tidal water = estuarine environment.

**Step 3 — Cross-reference the challenge prompt.**
"You can't beat nature" = nature reclaiming a man-made structure. The theme reinforces an abandoned industrial object where vegetation has fully taken over.

**Step 4 — Web search.**
Searching "ship covered in mangroves aerial" or "floating forest ship Australia" returns the **SS Ayrfield** immediately — it is one of the most-photographed abandoned ships in the world and features prominently on:
- Wikipedia: [SS Ayrfield](https://en.wikipedia.org/wiki/SS_Ayrfield)
- Numerous travel/photography sites calling it "the Floating Forest"

**Step 5 — Confirm identity.**
SS Ayrfield: a steel-hulled collier built 1911, used to carry coal and supply US troops in WWII, decommissioned 1972, towed to the Homebush Bay ship-breaking yard in Sydney, Australia, and abandoned. The ship-breakers never finished the job — the hull remained in Homebush Bay, and mangroves colonised the silt inside it. It now sits in the same bay that hosted the 2000 Sydney Olympics rowing venue.

**Step 6 — Format the flag.**
The challenge flag format is `boroCTF{...}`. The name is "SS Ayrfield" → lowercase + underscores → `ss_ayrfield`.

```
Flag: boroCTF{ss_ayrfield}
```

No solve script — submitted manually (auto-submission under `flag_submission: auto`).

## Flag & lesson

`boroCTF{ss_ayrfield}`

The SS Ayrfield ("Floating Forest") is a well-known landmark in Homebush Bay, Sydney. The aerial crop stripped the horizon/context that would make it immediately recognisable as a ship, but the structural cues (hull shape, bulkhead ribs, tidal water) were sufficient for identification. The challenge author's title "You can't beat nature" is a direct thematic clue confirming the nature-reclaiming-industry angle.

**Reusable takeaway:** overhead OSINT images are designed to remove orientation cues. Recover them by (1) identifying material/construction type, (2) identifying the object category, (3) searching for distinctive collocations of features (here: steel hull + mangroves + tidal water). Famous landmarks with heavy photography coverage will surface quickly in text search once you have the right query terms.
