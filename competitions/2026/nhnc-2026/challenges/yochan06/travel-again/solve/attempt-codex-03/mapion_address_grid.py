#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path


BASE = Path(__file__).resolve().parent
OUT = BASE / "mapion_grid"
OUT.mkdir(exist_ok=True)

BASE_URL = "https://www.mapion.co.jp/address/01638/78/"
UA = "Mozilla/5.0"


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    return data.decode("utf-8", "replace")


def coord(text: str) -> tuple[float, float] | None:
    m = re.search(r"let lat = (-?\d+\.\d+);\s*let lon = (-?\d+\.\d+);", text)
    if not m:
        return None
    return float(m.group(1)), float(m.group(2))


def main() -> None:
    index = fetch(BASE_URL)
    (OUT / "index.html").write_text(index)
    links = []
    for m in re.finditer(r'<a href="([^"]+)"[^>]*>(\d+)</a>', index):
        href, label = m.group(1), m.group(2)
        if "/address/01638/78" not in href:
            continue
        url = urllib.request.urljoin(BASE_URL, href)
        links.append((int(label), url))
    links = sorted(set(links))

    rows = []
    for number, url in links:
        text = fetch(url)
        (OUT / f"addr_{number}.html").write_text(text)
        c = coord(text)
        row = {"number": number, "url": url, "lat": None, "lon": None}
        if c:
            row.update({"lat": c[0], "lon": c[1]})
        rows.append(row)

    (OUT / "address_coords.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    print("number,lat,lon,url")
    for row in rows:
        print(f"{row['number']},{row['lat']},{row['lon']},{row['url']}")

    print("\nnearest to streetview match 42.701153,143.104197")
    target = (42.701153, 143.104197)
    with_dist = []
    for row in rows:
        if row["lat"] is None:
            continue
        dlat = (row["lat"] - target[0]) * 111_000
        dlon = (row["lon"] - target[1]) * 82_000
        with_dist.append((dlat * dlat + dlon * dlon, row))
    for _, row in sorted(with_dist)[:5]:
        print(f"{row['number']}: {row['lat']:.8f},{row['lon']:.8f}")


if __name__ == "__main__":
    main()
