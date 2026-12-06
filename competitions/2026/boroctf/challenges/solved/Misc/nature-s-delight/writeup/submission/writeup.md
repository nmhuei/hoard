# Nature's Delight — Misc — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{poland_spring}`

## 1. Solve script

Manual solve — no script. See `writeup/submission/solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout image shows a product barcode (`075720481279`) on a red label marked "NOT FOR SALE IN BOTTLE DEPOSIT STATES." Looking up the UPC in any barcode database (e.g. barcodelookup.com) resolves to **Poland Spring** natural spring water. The flag format `boroCTF{tag_maker}` asks for the brand name; the visual clues (red label, beverage regulatory text, GS1 prefix `075720` = Nestlé Waters / Poland Spring) all confirm it. Answer: `poland_spring`.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~2 min (single image lookup).

## 4. Steering / particular prompts (chain of thought)

Read the barcode digits directly from the image, noted the "NOT FOR SALE IN BOTTLE DEPOSIT STATES" text as a bottled-beverage identifier, and matched the red label + UPC prefix to Poland Spring. No tool beyond visual inspection of the handout image was needed.
