#!/usr/bin/env python3
from __future__ import annotations

import io
import json
import math
import re
import statistics
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw


BASE = Path(__file__).resolve().parent
OUT = BASE / "viewspot_shinsatsunai_182_probe"
OUT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"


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


def linefit(xs: list[float], ys: list[float]) -> tuple[float, float]:
    mx, my = statistics.mean(xs), statistics.mean(ys)
    denom = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / denom
    intercept = my - slope * mx
    return intercept, slope


def predict_address_centers() -> list[dict]:
    rows = json.loads((BASE / "mapion_grid" / "address_coords.json").read_text())
    rows = [r for r in rows if r.get("lat") is not None]
    centers: list[dict] = []
    for label, subset in [
        ("mapion_all_fit", rows),
        ("mapion_tail_ge155_fit", [r for r in rows if r["number"] >= 155]),
        ("mapion_tail_ge160_fit", [r for r in rows if r["number"] >= 160]),
    ]:
        xs = [r["number"] for r in subset]
        lat_i, lat_s = linefit(xs, [r["lat"] for r in subset])
        lon_i, lon_s = linefit(xs, [r["lon"] for r in subset])
        for n in [172, 176, 180, 182, 184, 188]:
            centers.append(
                {
                    "name": f"{label}_addr{n}",
                    "number": n,
                    "lat": lat_i + lat_s * n,
                    "lon": lon_i + lon_s * n,
                }
            )

    # Manual road-continuation sweep from known Mapion #170 toward the global #182 prediction.
    # This keeps the probe bounded while covering the likely village-road shoulder.
    centers.extend(
        [
            {"name": "road42_known_addr170", "lat": 42.69751624, "lon": 143.09937474},
            {"name": "road42_wsw_01", "lat": 42.6970, "lon": 143.0970},
            {"name": "road42_wsw_02", "lat": 42.6962, "lon": 143.0948},
            {"name": "road42_wsw_03", "lat": 42.6950, "lon": 143.0925},
            {"name": "road42_wsw_04", "lat": 42.6936, "lon": 143.0902},
            {"name": "road42_wsw_05", "lat": 42.6920, "lon": 143.0880},
            {"name": "road42_wsw_06", "lat": 42.6900, "lon": 143.0860},
            {"name": "global_addr182_guess", "lat": 42.6895, "lon": 143.0925},
        ]
    )
    return centers


def pano_search(lat: float, lon: float, radius: int = 220) -> list[dict]:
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
                + urllib.parse.urlencode(
                    {"cb_client": "maps_sv.tactile", "panoid": panoid, "x": x, "y": y, "zoom": zoom}
                )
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
        d.rectangle((0, 0, 768, 32), fill=(255, 255, 255))
        d.text(
            (6, 7),
            f"{idx:02d} {item['source']} pano={item['lat']:.6f},{item['lon']:.6f} qd={item['dist_m']:.0f}m",
            fill=(0, 0, 0),
        )
        full_thumbs.append(thumb)
        seg_w = pano.width // 4
        for seg in range(8):
            left = int((seg / 8) * pano.width)
            crop = wrap_crop(pano, left, seg_w).resize((512, 256))
            c = ImageDraw.Draw(crop)
            c.rectangle((0, 0, 512, 24), fill=(255, 255, 255))
            c.text((6, 6), f"{idx:02d} seg{seg} {item['source'][:18]}", fill=(0, 0, 0))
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
    centers = predict_address_centers()
    (OUT / "probe_centers.json").write_text(json.dumps(centers, ensure_ascii=False, indent=2), encoding="utf-8")
    print("centers")
    for c in centers:
        if c["name"].endswith("addr182") or c["name"].startswith("road42_") or c["name"] == "global_addr182_guess":
            print(f"  {c['name']}: {c['lat']:.7f},{c['lon']:.7f}")

    found = []
    seen = set()
    for c in centers:
        hits = pano_search(c["lat"], c["lon"])
        print(f"center={c['name']} {c['lat']:.7f},{c['lon']:.7f} hits={len(hits)}")
        for h in hits[:3]:
            if h["panoid"] in seen:
                continue
            seen.add(h["panoid"])
            h.update({"source": c["name"], "query_lat": c["lat"], "query_lon": c["lon"]})
            found.append(h)
            print(f"  {len(found)-1:02d} {h['panoid']} pano={h['lat']:.7f},{h['lon']:.7f} d={h['dist_m']:.1f}")
        if len(found) >= 24:
            break
    (OUT / "pano_candidates.json").write_text(json.dumps(found, ensure_ascii=False, indent=2), encoding="utf-8")
    make_contact(found)
    print(f"candidates={OUT / 'pano_candidates.json'}")
    print(f"contact={OUT / 'pano_contact_sheet.jpg'}")
    print(f"segments={OUT / 'segment_contact_sheet.jpg'}")


if __name__ == "__main__":
    main()
