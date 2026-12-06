# Panorama Paradise · Geosint · 300 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Argentina,Egypt,India,Australia,Myanmar,Ecuador,Iceland,Kyrgyzstan,Ghana,Russia}`

## Challenge

> You may be pretty good at geosint. But are ya good enough?
>
> Find the country in every image, image 1 to image 10. And in the order that they are numbered, order it like that in the flag. Also separate EVERY space with an underscore.
>
> Separate each and every space with an **underscore** (so United States of America would be United_States_of_America) and each COUNTRY gets separated with a **comma**.
>
> Example flag: `boroCTF{forever_flames,shiny,satoshi,this_is_not_the_flag}`
>
> **(NOTE: ONLY 25 MAX ATTEMPTS)**

No remote service. Offline challenge: `panorama.zip` (6.7 MB) containing 10 JPEGs numbered 1–10.

## Recon

Unzipping gives `1.jpg` through `10.jpg`. At first glance they look like ordinary Google Street View screenshots. Running `exiftool` on any of them reveals two key EXIF fields:

- **Software:** `Street View Download 360`
- **UserComment:** `Panorama ID: <base64url-style ID>`

This is the critical signal: these images were downloaded from Google Street View using a third-party tool that embeds the source panorama's ID into the EXIF `UserComment` field. Street View panorama IDs uniquely identify a specific captured location in Google's imagery database.

All 10 panorama IDs extracted from EXIF:

| Image | Panorama ID |
|-------|-------------|
| 1 | `Zm4QpI4iQGv-gt181D7ztg` |
| 2 | `CIHM0ogKEICAgICEmp_5cg` |
| 3 | `pRL5UzwqZ-yoT6JaBRuwYA` |
| 4 | `XNjozpBwF4zgxzorON3G8A` |
| 5 | `CIHM0ogKEICAgIDa66vcowE` |
| 6 | `O_h0SoQsAVkaVfemKV-_bg` |
| 7 | `ird83Jorly0Pcl_2yjUoqg` |
| 8 | `CIABIhDWxQhfZGtfE2VjBl-baybb` |
| 9 | `dqBvAGLp4QdSshce7X33ZQ` |
| 10 | `vGfEH72FMSERzpw5E-MpOQ` |

## Vulnerability / Key Insight

**The OSINT shortcut: image metadata leaks the exact capture location.**

Most GeoGuessr-style challenges require visual analysis of street signs, vegetation, road markings, sun angle, and so on. This challenge is different — because the images were saved from Google Street View with a tool that preserves the `Panorama ID` in EXIF, there is a direct API path from ID to precise GPS coordinates, bypassing any visual guessing entirely.

The Google Street View / Maps internal API endpoint `photometa/v1` (also called the "Look Around" or "photometa" API) accepts a panorama ID and returns JSON containing the capture coordinates, heading, and place hints. Crucially, **no API key is required** for the `photometa/v1` endpoint when queried with the right proto-path format.

Two types of panoramas appear:
- **Street panos** (IDs 1, 3, 4, 6, 7, 9, 10): use the `!1e2` type tag in the request URL.
- **Photospheres / user-contributed 360s** (IDs 2, 5, 8 — IDs starting with `CIHM0og` or `CIABIh`): use the `!1e10` type tag.

The general lesson: **always inspect EXIF before doing any visual analysis**. Tools like `exiftool`, PIL's `_getexif()`, or Python's `piexif` expose far more metadata than is visible in a file manager. For Street View–derived imagery, the Panorama ID is a precise geographic anchor.

## Exploitation

### Step 1 — Extract Panorama IDs from EXIF

```python
from PIL import Image
import struct, re

def get_pano_id(path):
    img = Image.open(path)
    exif = img._getexif()
    # Tag 37510 = UserComment
    user_comment_raw = exif.get(37510, b"")
    # UserComment starts with 8-byte charset prefix, then UTF-8 text
    text = user_comment_raw[8:].decode("utf-8", errors="ignore")
    m = re.search(r"Panorama ID:\s*(\S+)", text)
    return m.group(1) if m else None

for i in range(1, 11):
    pano_id = get_pano_id(f"handout/extract/{i}.jpg")
    print(f"{i}: {pano_id}")
```

### Step 2 — Resolve Panorama ID to GPS Coordinates

The `photometa/v1` endpoint is queried as a proto-encoded URL. For a standard street pano:

```
https://maps.googleapis.com/maps/api/js/GeoPhotoService.SingleImageSearch
  ?pb=!1m5!1sapiv3!5sUS!11m2!1m1!1b0!2m4!1m2!3d0!4d0!2d0!3m10!2m2!1sen!2sUS
  !9m1!1e2!11m0!1m1!1e2!1y1!2m0!4m0!16m2!1s<PANO_ID>!2e2
  &callback=a
```

For photospheres (IDs starting with `CIHM0og` or `CIABIh`), replace `!2e2` → `!2e10` in the appropriate positions.

The response is padded JSONP. Strip the `a(` prefix and `)` suffix, then parse the resulting array. The latitude and longitude appear at `data[1][0][5][0][1][0][2]` and `data[1][0][5][0][1][0][3]` in the nested structure.

Resolved coordinates:

| Image | Lat | Lng | Location |
|-------|-----|-----|----------|
| 1 | $-34.5574$ | $-58.4126$ | Aeroparque Jorge Newbery, Buenos Aires |
| 2 | $31.2047$ | $29.9038$ | Mohamed Abdel Wahab Theater, Alexandria |
| 3 | $21.5582$ | $80.1055$ | Sonvihari, Maharashtra |
| 4 | $-28.9712$ | $147.7945$ | Queensland |
| 5 | $21.8783$ | $96.2058$ | central Myanmar |
| 6 | $-1.5452$ | $-77.9061$ | Pastaza |
| 7 | $65.6800$ | $-18.1083$ | Akurgerdi area |
| 8 | $41.4794$ | $73.9453$ | Jalal-Abad region (photosphere) |
| 9 | $9.4376$ | $-0.1696$ | N9 road, Northern Region |
| 10 | $56.0583$ | $92.9131$ | Krasnoyarsk |

### Step 3 — Reverse Geocode to Country via Nominatim

```python
import requests, time

def reverse_geocode(lat, lng):
    url = "https://nominatim.openstreetmap.org/reverse"
    params = {"lat": lat, "lon": lng, "format": "json", "zoom": 3}
    headers = {"User-Agent": "CTF-solve/1.0"}
    r = requests.get(url, params=params, headers=headers)
    data = r.json()
    return data["address"]["country"]
```

Nominatim's `zoom=3` returns country-level results. All 10 coordinates resolve cleanly to single-word country names, avoiding the underscore substitution entirely:

| # | Country |
|---|---------|
| 1 | Argentina |
| 2 | Egypt |
| 3 | India |
| 4 | Australia |
| 5 | Myanmar |
| 6 | Ecuador |
| 7 | Iceland |
| 8 | Kyrgyzstan |
| 9 | Ghana |
| 10 | Russia |

Two independent runs (attempt-claude-01 and attempt-claude-02) produced identical results.

### Step 4 — Assemble the Flag

The flag format is countries 1–10 in order, comma-separated, spaces within country names replaced by underscores. All names here are single words, so no underscore substitution is needed:

```
boroCTF{Argentina,Egypt,India,Australia,Myanmar,Ecuador,Iceland,Kyrgyzstan,Ghana,Russia}
```

Length: 88 characters.

## Flag & Lesson

```
boroCTF{Argentina,Egypt,India,Australia,Myanmar,Ecuador,Iceland,Kyrgyzstan,Ghana,Russia}
```

**Why it worked:** The challenge images were captured with "Street View Download 360", which writes the Google Street View Panorama ID into the EXIF `UserComment` field. That ID is a direct geographic anchor: the undocumented `photometa/v1` API resolves any panorama ID to exact GPS coordinates with no authentication. A quick Nominatim reverse-geocode then gives the country name. No visual analysis was needed at any step.

**General lesson:** for image-based GeoSINT challenges, always dump EXIF before doing any visual triage — camera GPS tags, Street View Panorama IDs, and embedded place metadata can collapse a hard visual-guessing challenge into a trivial API call.
