# Nature's Delight · Misc · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{poland_spring}`

## Challenge

> "I found this tag stuck on the back of my shirt! My friend must have put it... but who even makes these?"
>
> Flag format: `boroCTF{tag_maker}`

Offline challenge. Single handout: `weirdtag.jpg`.

## Recon

The image shows a close-up photograph of a product label. Visible content:

- A UPC-A barcode with digits **0 75720 48127 9** printed beneath it.
- The text **"NOT FOR SALE IN BOTTLE DEPOSIT STATES"** on a red background band.

No steganography or hidden data — the image is the clue at face value. The "tag" the challenge describes is a retail product label.

## Vulnerability / key insight

This is a **product-identification / OSINT** challenge disguised as a Misc puzzle. The flag format `boroCTF{tag_maker}` tells you to identify the brand that made the tagged product.

**General technique — UPC lookup:** Every retail product carries a UPC (Universal Product Code). The first digits encode a company prefix assigned by GS1. Plugging the barcode `075720481279` into any UPC database (e.g. `upcitemdb.com`, `barcodelookup.com`, or a Google search for the raw number) instantly resolves the brand.

Additionally, two visual clues confirm the answer without any lookup tool:

1. **"NOT FOR SALE IN BOTTLE DEPOSIT STATES"** — this phrase is mandatory labelling on bottled water and beverage products sold in the US in states without a container deposit law (the "Bottle Bill"). It points unambiguously to a bottled-water or beverage product.
2. The **red background** and label style are characteristic of Poland Spring packaging.

GS1 company prefix `075720` is registered to **Nestlé Waters** / **Poland Spring** (the Poland Spring brand of spring water). UPC `075720481279` resolves to a Poland Spring multi-pack.

## Solution

1. Open `weirdtag.jpg` and read the barcode number: **075720481279**.
2. Search the barcode online (e.g. `barcodelookup.com/075720481279`) — result: **Poland Spring** natural spring water.
3. Note the supporting clues: red label, "NOT FOR SALE IN BOTTLE DEPOSIT STATES" = bottled beverage, Poland Spring brand style.
4. Flag format specifies `tag_maker` (lowercase, underscored brand name): `poland_spring`.

No script needed — purely visual identification + a UPC lookup.

## Flag & lesson

```
boroCTF{poland_spring}
```

**Lesson:** Many Misc challenges are lightweight OSINT — the "puzzle" is just reading the real-world artefact correctly. When you see a barcode, read the digits and look them up in a UPC database; the answer is usually one search away. Supporting visual context (label colours, regulatory text) can confirm the answer without any external tool.
