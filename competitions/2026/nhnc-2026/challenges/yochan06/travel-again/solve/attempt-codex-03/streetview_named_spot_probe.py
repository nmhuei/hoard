#!/usr/bin/env python3
from __future__ import annotations

import io
import json
import math
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw


BASE = Path(__file__).resolve().parent
OUT = BASE / "streetview_named_spot"
OUT.mkdir(exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

# Evidence-driven centers:
# - Mapion address-list center for Higashitotsuta East 5 line.
# - Nominatim road/quarter center for Higashitotsuta East 5 line.
# - Search-result address says View Spot Shinsatsunai is on village road 42,
#   near Higashitotsuta East 5 line 182-8.
CENTERS = [
    {"name": "mapion_higashitotsuta_e5", "lat": 42.69817183, "lon": 143.10303826},
    {"name": "osm_higashitotsuta_e5_quarter", "lat": 42.7046380, "lon": 143.1071260},
    {"name": "road42_probe_w", "lat": 42.6995, "lon": 143.0995},
    {"name": "road42_probe_center", "lat": 42.7010, "lon": 143.1045},
    {"name": "road42_probe_e", "lat": 42.7025, "lon": 143.1095},
    {"name": "viewpoint_map_no8_guess", "lat": 42.7050, "lon": 143.1035},
]


def fetch(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.google.com/"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def haversine(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 6371000 * 2 * math.asin(math.sqrt(h))


def pano_search(lat: float, lon: float, radius: int = 250) -> list[dict]:
    pb = (
        f"!1m5!1sapiv3!5sUS!11m2!1m1!1b0"
        f"!2m4!1m2!3d{lat}!4d{lon}!2d{radius}"
        "!3m10!2m2!1sen!2sGB!9m1!1e2"
        "!11m4!1m3!1e2!2b1!3e2"
        "!4m10!1e1!1e2!1e3!1e4!1e8!1e6!5m1!1e2!6m1!1e2"
    )
    url = (
        "https://maps.googleapis.com/maps/api/js/GeoPhotoService.SingleImageSearch?pb="
        + urllib.parse.quote(pb, safe="!")
        + "&callback=callbackfunc"
    )
    raw = fetch(url).decode("utf-8", "replace")
    (OUT / f"search_{lat:.6f}_{lon:.6f}.txt").write_text(raw)
    hits = []
    for m in re.finditer(
        r'\[\[2,"([^"]+)"\],null,\[\[null,null,(-?\d+\.\d+),(-?\d+\.\d+)\]',
        raw,
    ):
        pid, plat, plon = m.group(1), float(m.group(2)), float(m.group(3))
        hits.append({"panoid": pid, "lat": plat, "lon": plon, "dist_m": haversine((lat, lon), (plat, plon))})
    if not hits:
        m = re.search(r'\[2,"([^"]+)"\]', raw)
        c = re.search(r'\[null,null,(-?\d+\.\d+),(-?\d+\.\d+)\]', raw)
        if m and c:
            plat, plon = float(c.group(1)), float(c.group(2))
            hits.append({"panoid": m.group(1), "lat": plat, "lon": plon, "dist_m": haversine((lat, lon), (plat, plon))})
    hits.sort(key=lambda h: h["dist_m"])
    return hits


def download_pano(panoid: str, zoom: int = 3) -> Image.Image:
    cols = 2**zoom
    rows = 2 ** (zoom - 1)
    tile_size = 512
    pano = Image.new("RGB", (cols * tile_size, rows * tile_size), "white")
    for y in range(rows):
        for x in range(cols):
            tile_url = (
                "https://streetviewpixels-pa.googleapis.com/v1/tile?"
                + urllib.parse.urlencode(
                    {
                        "cb_client": "maps_sv.tactile",
                        "panoid": panoid,
                        "x": x,
                        "y": y,
                        "zoom": zoom,
                    }
                )
            )
            try:
                img = Image.open(io.BytesIO(fetch(tile_url))).convert("RGB")
                pano.paste(img, (x * tile_size, y * tile_size))
            except Exception as e:
                print(f"tile_fail {panoid} z{zoom} x{x} y{y}: {e}")
    return pano


def wrap_crop(img: Image.Image, left: int, width: int) -> Image.Image:
    if left + width <= img.width:
        return img.crop((left, img.height // 4, left + width, img.height * 3 // 4))
    part1 = img.crop((left, img.height // 4, img.width, img.height * 3 // 4))
    part2 = img.crop((0, img.height // 4, (left + width) % img.width, img.height * 3 // 4))
    out = Image.new("RGB", (width, part1.height), "white")
    out.paste(part1, (0, 0))
    out.paste(part2, (part1.width, 0))
    return out


def make_contact(panos: list[dict], zoom: int = 3) -> None:
    thumbs = []
    segment_thumbs = []
    for idx, item in enumerate(panos):
        panoid = item["panoid"]
        pano_path = OUT / f"pano_{idx:02d}_{panoid}_z{zoom}.jpg"
        if pano_path.exists():
            pano = Image.open(pano_path).convert("RGB")
        else:
            pano = download_pano(panoid, zoom=zoom)
            pano.save(pano_path, quality=88)
            time.sleep(0.2)

        thumb = pano.resize((768, 384))
        draw = ImageDraw.Draw(thumb)
        label = f"{idx:02d} {item['source']} {item['lat']:.6f},{item['lon']:.6f} d={item['dist_m']:.0f}m"
        draw.rectangle((0, 0, 768, 28), fill=(255, 255, 255))
        draw.text((8, 8), label, fill=(0, 0, 0))
        thumbs.append(thumb)

        seg_w = pano.width // 4
        for seg in range(8):
            # 8 overlapping half-panorama crops: enough to spot road furniture and barns.
            left = int((seg / 8.0) * pano.width)
            crop = wrap_crop(pano, left, seg_w).resize((512, 256))
            d = ImageDraw.Draw(crop)
            d.rectangle((0, 0, 512, 24), fill=(255, 255, 255))
            d.text((6, 6), f"{idx:02d} seg{seg}", fill=(0, 0, 0))
            segment_thumbs.append(crop)

    contact_cols = 2
    contact_rows = math.ceil(len(thumbs) / contact_cols)
    sheet = Image.new("RGB", (contact_cols * 768, contact_rows * 384), "white")
    for idx, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((idx % contact_cols) * 768, (idx // contact_cols) * 384))
    sheet.save(OUT / "pano_contact_sheet.jpg", quality=90)

    seg_cols = 4
    seg_rows = math.ceil(len(segment_thumbs) / seg_cols)
    seg_sheet = Image.new("RGB", (seg_cols * 512, seg_rows * 256), "white")
    for idx, thumb in enumerate(segment_thumbs):
        seg_sheet.paste(thumb, ((idx % seg_cols) * 512, (idx // seg_cols) * 256))
    seg_sheet.save(OUT / "segment_contact_sheet.jpg", quality=90)


def main() -> None:
    found = []
    seen = set()
    for c in CENTERS:
        hits = pano_search(c["lat"], c["lon"])
        print(f"center={c['name']} {c['lat']:.7f},{c['lon']:.7f} hits={len(hits)}")
        for h in hits[:3]:
            if h["panoid"] in seen:
                continue
            seen.add(h["panoid"])
            h.update({"source": c["name"], "query_lat": c["lat"], "query_lon": c["lon"]})
            found.append(h)
            print(f"  {len(found)-1:02d} {h['panoid']} pano={h['lat']:.7f},{h['lon']:.7f} d={h['dist_m']:.1f}")
        if len(found) >= 12:
            break
    (OUT / "pano_candidates.json").write_text(json.dumps(found, ensure_ascii=False, indent=2))
    make_contact(found)
    print(OUT / "pano_candidates.json")
    print(OUT / "pano_contact_sheet.jpg")
    print(OUT / "segment_contact_sheet.jpg")


if __name__ == "__main__":
    main()
