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
OUT = BASE / "viewspot_higashitotsuta_142_5_probe"
OUT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

# Qchizu / Digital Agency ABR row coordinate for:
# ビュースポット東戸蔦 北海道河西郡中札内村東戸蔦東6線142-5
TARGET = {"name": "qchizu_higashitotsuta_142_5", "lat": 42.714111268, "lon": 143.122360103}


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


def offset(lat: float, lon: float, north_m: float, east_m: float) -> tuple[float, float]:
    return lat + north_m / 111_320.0, lon + east_m / (111_320.0 * math.cos(math.radians(lat)))


def centers() -> list[dict]:
    pts = [TARGET]
    # Cover the road shoulder and nearby pano capture positions. The marker itself can sit
    # several meters off the road, while Street View is captured on the road centerline.
    for i, (north, east) in enumerate(
        [
            (0, 0),
            (0, -80),
            (0, 80),
            (80, 0),
            (-80, 0),
            (120, -120),
            (-120, 120),
            (180, -180),
            (-180, 180),
            (250, -250),
            (-250, 250),
        ]
    ):
        lat, lon = offset(TARGET["lat"], TARGET["lon"], north, east)
        pts.append({"name": f"offset_n{north:+.0f}_e{east:+.0f}", "lat": lat, "lon": lon})
    return pts


def pano_search(lat: float, lon: float, radius: int = 350) -> list[dict]:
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
    (OUT / f"search_{lat:.6f}_{lon:.6f}.txt").write_text(raw, encoding="utf-8")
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
                + urllib.parse.urlencode({"cb_client": "maps_sv.tactile", "panoid": panoid, "x": x, "y": y, "zoom": zoom})
            )
            try:
                img = Image.open(io.BytesIO(fetch(tile_url))).convert("RGB")
                pano.paste(img, (x * tile_size, y * tile_size))
            except Exception as e:
                print(f"tile_fail {panoid} z{zoom} x{x} y{y}: {e}")
    return pano


def wrap_crop(img: Image.Image, left: int, width: int) -> Image.Image:
    top = img.height // 4
    bottom = img.height * 3 // 4
    if left + width <= img.width:
        return img.crop((left, top, left + width, bottom))
    part1 = img.crop((left, top, img.width, bottom))
    part2 = img.crop((0, top, (left + width) % img.width, bottom))
    out = Image.new("RGB", (width, part1.height), "white")
    out.paste(part1, (0, 0))
    out.paste(part2, (part1.width, 0))
    return out


def make_contact(panos: list[dict], zoom: int = 3) -> None:
    full_thumbs = []
    seg_thumbs = []
    for idx, item in enumerate(panos):
        panoid = item["panoid"]
        pano_path = OUT / f"pano_{idx:02d}_{panoid}_z{zoom}.jpg"
        if pano_path.exists():
            pano = Image.open(pano_path).convert("RGB")
        else:
            pano = download_pano(panoid, zoom=zoom)
            pano.save(pano_path, quality=88)
            time.sleep(0.15)

        thumb = pano.resize((768, 384))
        d = ImageDraw.Draw(thumb)
        d.rectangle((0, 0, 768, 36), fill=(255, 255, 255))
        d.text(
            (6, 7),
            f"{idx:02d} {item['source']} pano={item['lat']:.6f},{item['lon']:.6f} qd={item['dist_m']:.0f}m targetd={item['target_dist_m']:.0f}m",
            fill=(0, 0, 0),
        )
        full_thumbs.append(thumb)

        seg_w = pano.width // 4
        for seg in range(8):
            left = int((seg / 8) * pano.width)
            crop = wrap_crop(pano, left, seg_w).resize((512, 256))
            c = ImageDraw.Draw(crop)
            c.rectangle((0, 0, 512, 24), fill=(255, 255, 255))
            c.text((6, 6), f"{idx:02d} seg{seg} targetd={item['target_dist_m']:.0f}m", fill=(0, 0, 0))
            seg_thumbs.append(crop)

    cols = 2
    rows = math.ceil(len(full_thumbs) / cols)
    sheet = Image.new("RGB", (cols * 768, rows * 384), "white")
    for i, thumb in enumerate(full_thumbs):
        sheet.paste(thumb, ((i % cols) * 768, (i // cols) * 384))
    sheet.save(OUT / "pano_contact_sheet.jpg", quality=90)

    seg_cols = 4
    seg_rows = math.ceil(len(seg_thumbs) / seg_cols)
    seg_sheet = Image.new("RGB", (seg_cols * 512, seg_rows * 256), "white")
    for i, thumb in enumerate(seg_thumbs):
        seg_sheet.paste(thumb, ((i % seg_cols) * 512, (i // seg_cols) * 256))
    seg_sheet.save(OUT / "segment_contact_sheet.jpg", quality=90)


def main() -> None:
    cs = centers()
    (OUT / "probe_centers.json").write_text(json.dumps(cs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"target={TARGET['lat']:.9f},{TARGET['lon']:.9f}")

    found = []
    seen = set()
    for c in cs:
        hits = pano_search(c["lat"], c["lon"])
        print(f"center={c['name']} {c['lat']:.7f},{c['lon']:.7f} hits={len(hits)}")
        for h in hits[:4]:
            if h["panoid"] in seen:
                continue
            seen.add(h["panoid"])
            h.update(
                {
                    "source": c["name"],
                    "query_lat": c["lat"],
                    "query_lon": c["lon"],
                    "target_dist_m": haversine((TARGET["lat"], TARGET["lon"]), (h["lat"], h["lon"])),
                }
            )
            found.append(h)
            print(
                f"  {len(found)-1:02d} {h['panoid']} pano={h['lat']:.7f},{h['lon']:.7f} "
                f"qd={h['dist_m']:.1f} targetd={h['target_dist_m']:.1f}"
            )
        if len(found) >= 24:
            break
    found.sort(key=lambda x: x["target_dist_m"])
    (OUT / "pano_candidates.json").write_text(json.dumps(found, ensure_ascii=False, indent=2), encoding="utf-8")
    make_contact(found)
    print(f"candidates={OUT / 'pano_candidates.json'}")
    print(f"contact={OUT / 'pano_contact_sheet.jpg'}")
    print(f"segments={OUT / 'segment_contact_sheet.jpg'}")


if __name__ == "__main__":
    main()
