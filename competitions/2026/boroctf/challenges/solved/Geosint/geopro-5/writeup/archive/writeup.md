# Geopro 5 · Geosint · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Oman}`

## Challenge

> What country am I in? Note: ONLY 5 GUESSES. flag format: boroCTF{country}

A single image (`Country.png`) is provided. No remote service. The task is to identify the country shown in the image from visual clues alone — with only 5 submission attempts permitted.

## Recon

The handout is one file: `handout/Country.png`.

Opening it reveals a **Google Street View panorama** of an outdoor automotive/garage district. Key observations at a glance:

- **Terrain:** flat, sandy, arid ground with a distant ridgeline/mountain silhouette visible at the far right horizon; completely clear blue sky; no vegetation. Classic Gulf / Arabian Peninsula dry landscape.
- **Signage language:** all shop signs are bilingual — Arabic text paired with English. Arabic script in this region narrows the country set to the Gulf states (Saudi Arabia, UAE, Oman, Kuwait, Qatar, Bahrain, Yemen, Jordan…).
- **Business types:** automotive repair cluster — signs read "REPAIR TIRES & RINGS", "CAR CLEANING & POLISHING", "WASHING & POLISHING OF MOTOR VEHICLE", "NEW AUTO SPARE PARTS SALE". This type of concentrated roadside auto-repair strip is extremely common across Oman and the wider Gulf.
- **Architecture:** low, flat-roofed concrete block buildings with exposed blockwork and simple coloured signboards. Characteristic of small commercial strips in Oman's interior towns and outskirts of cities like Muscat, Sohar, and Nizwa.
- **Google Street View watermark** visible in one crop (© 2026 Google), confirming the source as Street View — useful because Street View coverage in some Gulf countries is limited and can help narrow candidates.
- **Mountains:** the rocky, jagged mountain profile visible at the far right background is consistent with the **Al Hajar range** of northern Oman, which borders the Gulf of Oman coastline. The UAE also has the Hajar range on its eastern side, but the building style and the specific mix of shop signs lean Omani.

No GPS metadata was available in the image (screenshot/crop of Street View, not an original photograph with EXIF).

Crops were made from the full panorama (stored in `solve/attempt-claude-01/crops/`) to isolate: the mountain silhouette, sign text, architectural details, and the Google watermark.

## Vulnerability / key insight

**GeoGuessr-style country identification uses a convergence of weak signals.**

No single clue is definitive by itself. The method is:

1. **Language of signage** → Arabic script, immediately rules out non-Arab world; English bilingual presence points to an anglophone-influenced Gulf state or Levant.
2. **Landscape / terrain type** → dry, flat sandy plain with bare rocky mountains = Arabian Peninsula interior or coast.
3. **Architectural vernacular** → the plain blockwork buildings with painted sign panels and the coloured signboard colour palette (yellow-green-white) are typical of Oman's roadside commercial strip rather than the more polished look of UAE shopping districts.
4. **Business cluster theme** → informal automotive repair zones of this density are very characteristic of Omani highway towns (e.g. Barka, Rustaq, Sur outskirts).
5. **Mountain silhouette** → the Al Hajar Mountains (shared by Oman and easternmost UAE), but in context of the other signals this points to northern Oman.
6. **Street View watermark year (2026)** — not diagnostic for country but confirms a contemporary capture.

General lesson: in geo-identification, build a weighted multi-signal case. No single clue locks the answer; accumulate overlapping evidence until one country becomes the only consistent explanation. Use crops to isolate and examine small details (text, road markings, pole colours, licence-plate shapes) that are invisible at full-image scale.

## Exploitation (step-by-step solve)

1. **Open `Country.png`** — immediately note Arabic signs + English bilingual, arid Gulf landscape. Short-list: Saudi Arabia, UAE, Oman, Kuwait.

2. **Crop and zoom the signs** (done manually in Preview / any image editor, or with Python PIL):
   - `sign0.png` → "REPAIR TIRES & RINGS" (Dunlop branding visible, orange-yellow sign). Dunlop tyre shops are everywhere in Oman and UAE.
   - `sign1.png` → "AUTO SPARE PARTS SALE" + Arabic text "الإصلاح الجديد للسيارات" ("New Auto Repair Cars"). Language and layout consistent with Oman.
   - `sign2.png / sign3.png` → "CAR CLEANING & POLISHING" / "WASHING & POLISHING OF MOTOR VEHICLE" in Arabic+English.
   - `poles.png` → close-up of the car-cleaning building; signboard typeface and colour palette (blue, green, yellow on white) match Omani commercial aesthetic.

3. **Crop the horizon** (`mountains.png`) — shows the faint silhouette of bare rocky mountains. The Al Hajar range in northern Oman produces exactly this profile when viewed from the flat coastal/inland plain.

4. **Check the terrain and ground** — flat paved/sandy lot, no grass, no markings. Combined with the mountain profile: almost certainly northern Oman (Muscat Governorate or Al Batinah).

5. **Rule out UAE** — UAE auto-repair strips tend to be in purpose-built industrial areas with more uniform signage and different architectural finish. The informality and sign style here favours Oman.

6. **Rule out Saudi Arabia** — Saudi commercial Arabic script tends to have different font choices and the landscape near Riyadh/Jeddah has different mountain profiles; also the specific yellow-green signboard palette is less common there.

7. **Conclusion: Oman** — all signals converge. With only 5 guesses, commit confidently.

8. **Submit:** `boroCTF{Oman}` — accepted ✓.

### No solve script — this was a fully manual visual analysis

The solve involved: opening the image, making crops to examine details, applying GeoGuessr visual heuristics, and submitting the answer. No code was required.

## Flag & lesson

```
boroCTF{Oman}
```

**Why it worked:** The image is a Google Street View capture of an automotive repair strip in Oman. The convergence of Arabic+English bilingual signage, the bare Al Hajar mountain silhouette, the flat arid terrain, and the informal blockwork architecture of Omani roadside commercial zones all point unambiguously to Oman. No single clue was decisive — the solve required reading several weak signals in aggregate and ruling out the nearby competitors (UAE, Saudi Arabia, Kuwait).

**Transferable GeoSINT lesson:** For country-level geolocation from a single image, work top-down: hemisphere → continent → language/region → specific country. Crops are essential — zoom into signs, poles, road markings, and horizon lines. With a guess limit, accumulate at least 3–4 independent confirming signals before committing.
