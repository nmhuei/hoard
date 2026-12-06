# Geopro 1 · Geosint · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Vadodara}`

## Challenge

> Find the city this image was taken in.
>
> Flag format: `boroCTF{city_name}` (replace any space with an underscore)

Offline challenge — single image handout, no remote service.

## Recon

Handout: `geosint.png` — 406×205 RGBA PNG, ~105 KB.

First checks:
- `exiftool geosint.png` — no GPS coordinates, no creation timestamp, no useful metadata.
- `strings geosint.png` — only standard PNG chunk noise; no embedded location strings.
- Dimensions are small (cropped/compressed); Lanczos upscaling was applied to get a cleaner look at architectural detail (producing `upscaled.png`, `left.png`, `right.png` in the attempt folder).

Image content — two ornate golden-sandstone structures against an overcast sky:
- **Left:** tall square tower topped with a central pinnacle and four corner chhatris (small domed kiosks) — classic Indo-Saracenic vocabulary.
- **Right:** a large bulbous/ribbed cupola dome with a tall finial spike rising from it.

No people, signage, vehicles, or text visible. The challenge is purely architectural identification.

## Vulnerability / Key Insight

**Geosint with no EXIF = architectural fingerprinting.** The workflow is:

1. **Style identification** — determine the architectural school. Here: *Indo-Saracenic Revival*, a British-Indian hybrid style (Mughal domes + chhatris + Hindu finials over a Western structural skeleton), typically built in late 19th-century princely states.
2. **Material identification** — golden-buff sandstone (common in Gujarat and Rajasthan; narrower than the whole of India).
3. **Silhouette matching** — the specific combination of a tall square tower flanked by corner chhatris *plus* a large ribbed cupola is not a generic motif; it is a building-specific skyline. Cross-reference against well-documented palaces and public buildings in the region.
4. **Database / memory recall** — **Laxmi Vilas Palace**, Vadodara (Baroda), Gujarat, built 1878–1890 for Maharaja Sayajirao Gaekwad III, is documented as having exactly this skyline: "a central cupola, a tall clock/corner tower, chhatris, and Bengal roofs." The scale and material also match.

The general lesson: when there is no metadata, lean on **architectural vocabulary** (style, material, silhouette geometry) as your evidence chain. Each element individually is ambiguous; together they converge on a single building or a very short list.

## Exploitation

No scripting required — this is a manual OSINT/Geosint identification.

**Step-by-step:**

1. Open `geosint.png`. Note the two prominent structures.
2. Identify the style as **Indo-Saracenic Revival** from the chhatris and bulbous domes.
3. Narrow the material to **golden sandstone** → likely Gujarat or Rajasthan, India.
4. The left tower with four corner chhatris + the right large cupola with a tall finial is a recognisable silhouette. Search or recall **famous Indo-Saracenic palaces** in Gujarat.
5. Match to **Laxmi Vilas Palace, Vadodara** — the largest private residence built during the British Raj, whose skyline is uniquely described by this tower+cupola composition.
6. City name: **Vadodara** (formerly Baroda). Flag format requires no spaces.

Candidate flag assembled: `boroCTF{Vadodara}` — submitted and accepted.

> **Note:** `boroCTF{Baroda}` (the historical British-era name) was identified as a fallback in case the primary was rejected, but `Vadodara` was correct on the first submission.

## Flag & Lesson

```
boroCTF{Vadodara}
```

**Why it worked:** Laxmi Vilas Palace has a distinctive skyline pairing (tall chhatri-cornered tower + large ribbed cupola) that is visually unique among well-photographed Indian palaces. Even with no metadata and a small/low-resolution image, architectural style + material + silhouette geometry triaged it to a short list of one.

**Lesson for Geosint:** when GPS/EXIF is absent, build an evidence chain from visual elements — style era, construction material, distinctive structural motifs — and match against documented landmarks. The rarer and more specific the combination, the faster the convergence.
