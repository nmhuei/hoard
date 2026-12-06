#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ExifTags


OUT = Path(__file__).resolve().parent / "mickey_hidaka_blog"
OUT.mkdir(exist_ok=True)
PAGE = "https://mickey24da.hatenablog.com/entry/2026/02/05/220444"
UA = "Mozilla/5.0 CTF OSINT"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as resp:
        return resp.read()


def exif_summary(path: Path) -> dict:
    try:
        im = Image.open(path)
        raw = im.getexif()
    except Exception as e:
        return {"error": repr(e)}
    tags = {}
    for k, v in raw.items():
        name = ExifTags.TAGS.get(k, str(k))
        if name in {"GPSInfo", "DateTime", "DateTimeOriginal", "Make", "Model", "Software"}:
            tags[name] = str(v)
    return tags


def make_sheet(paths: list[Path]) -> None:
    tiles = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.thumbnail((420, 260), Image.LANCZOS)
        tile = Image.new("RGB", (460, 330), "white")
        tile.paste(im, ((460 - im.width) // 2, 8))
        d = ImageDraw.Draw(tile)
        d.text((8, 278), p.name, fill=(0, 0, 0))
        tiles.append(tile)
    cols = 3
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 460, rows * 330), "white")
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i % cols) * 460, (i // cols) * 330))
    sheet.save(OUT / "mickey_contact_sheet.jpg", quality=92)


def main() -> None:
    page = fetch(PAGE).decode("utf-8", "replace")
    (OUT / "page.html").write_text(page, encoding="utf-8")
    urls = re.findall(r"https://cdn-ak\.f\.st-hatena\.com/images/fotolife/M/Mickey24da/20260205/\d+\.jpg", page)
    urls = list(dict.fromkeys(urls))
    # The relevant section starts at "山を眺めた場所"; keep all page images, then mark the
    # source-order indices in the JSON so the section can be reviewed reproducibly.
    paths = []
    records = []
    for i, url in enumerate(urls, 1):
        path = OUT / f"img_{i:02d}_{Path(url).name}"
        path.write_bytes(fetch(url))
        paths.append(path)
        records.append({"index": i, "url": url, "path": str(path), "exif": exif_summary(path)})
    (OUT / "images.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    make_sheet(paths)
    print(f"downloaded={len(paths)}")
    print(f"page={PAGE}")
    for rec in records:
        print(f"{rec['index']:02d} {Path(rec['path']).name} exif={rec['exif']}")
    print(f"sheet={OUT / 'mickey_contact_sheet.jpg'}")


if __name__ == "__main__":
    main()
