# Geopro 4 · Geosint · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{rizal_street}`

## Challenge

> Find the streetname. :D  flag format: `boroCTF{street_name}`

Offline challenge. Single handout file: `handout/street.png`.

## Recon

`street.png` (2557 × 838 px) is a Google Street View screenshot showing a two-storey commercial strip with a Maps pin (orange restaurant icon) visible. No EXIF GPS data is embedded in the PNG.

Readable text visible in the image:

| Text | Location in frame |
|---|---|
| **"Pizza Junction"** | Right side — large brown-facade restaurant building, Google restaurant pin on it |
| **"MEDICUS"** | Centre — blue two-storey building, pharmacy / diagnostics signage |
| **"SEE DENTAL CLINIC"** | Centre-left — green-awning storefront |

Additional context clues: tricycles (pedicabs), a jeepney, motorcycles, and the building style all indicate the **Philippines**.

## Vulnerability / key insight

Geosint challenges resolve through **landmark pivoting**: identify the most distinctive named business or structure in the image, then search online directories for its address. The key technique is:

1. Extract every readable text label (signs, storefronts, awnings, partial plates).
2. Pivot on the most *unique* name first — a chain restaurant brand + a non-chain local name together nearly guarantee a single location match.
3. Obtain a second independent confirmation from a different landmark to rule out name collisions.

"Pizza Junction" is an uncommon brand; a single Tripadvisor / local-directory lookup resolves it to a specific street. "Medicus" provides a second, independent data point that confirms the same address without relying on the first.

## Exploitation (step by step)

**Step 1 — read the image**

Open `street.png`. Note the Google Maps pin on the right-side building labelled "Pizza Junction" and the blue building in the centre labelled "MEDICUS".

**Step 2 — pivot on "Pizza Junction"**

Search: `"Pizza Junction" Philippines` in a search engine or Tripadvisor.

Result: **Pizza Junction, Rizal Street, Roxas City, Capiz Province, Panay Island, Visayas, Philippines** (phone +63 36 621 0704; listed as "beside President's Inn").

**Step 3 — independent confirmation via "MEDICUS"**

Search: `Medicus Philippines Roxas City`.

Result: **Medicus diagnostics / pharmacy**, also listed on Rizal Street, Roxas City, Capiz — confirms the same street independently.

**Step 4 — format the flag**

The challenge format is `boroCTF{street_name}` with spaces replaced by underscores and all lowercase:

> Rizal Street → `rizal_street`

```
boroCTF{rizal_street}
```

No script needed; the solve is fully manual OSINT research.

## Flag & lesson

```
boroCTF{rizal_street}
```

**Why it worked:** Two independent business landmarks ("Pizza Junction" and "MEDICUS") both resolve to Rizal Street, Roxas City via public online directories — one lookup is enough to find the street, a second rules out coincidence.

**General lesson:** In street-level Geosint, always aim for at least two independent landmarks confirming the same address. A single business name can share a chain or a namesake elsewhere; a second unrelated business narrowing to the same street makes the identification robust. Local Philippine city directories, Tripadvisor, and Google Maps search all carry these small business listings with precise street addresses.
