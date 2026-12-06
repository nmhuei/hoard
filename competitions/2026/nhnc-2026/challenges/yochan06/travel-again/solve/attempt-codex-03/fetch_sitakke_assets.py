#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html
import io
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ExifTags


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
HANDOUT = ROOT / "handout" / "travel_again.jpg"
OUT = BASE / "sitakke_18470"
OUT.mkdir(exist_ok=True)

URL = "https://sitakke.jp/post/18470/"
UA = "Mozilla/5.0"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read()


def img_hash(img: Image.Image) -> str:
    small = img.convert("L").resize((16, 16))
    pixels = list(small.getdata())
    avg = sum(pixels) / len(pixels)
    bits = "".join("1" if p > avg else "0" for p in pixels)
    return hex(int(bits, 2))[2:].rjust(64, "0")


def hamming_hex(a: str, b: str) -> int:
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def exif_summary(img: Image.Image) -> dict:
    raw = img.getexif()
    out = {}
    for k, v in raw.items():
        name = ExifTags.TAGS.get(k, str(k))
        if isinstance(v, bytes):
            v = v[:64].hex()
        out[name] = str(v)[:300]
    return out


def main() -> None:
    page = fetch(URL).decode("utf-8", "replace")
    (OUT / "page.html").write_text(page)

    image_urls = set()
    for m in re.finditer(r'(?:src|data-src|content)="([^"]+\.(?:jpg|jpeg|png|webp)(?:\?[^"]*)?)"', page, re.I):
        u = html.unescape(m.group(1))
        image_urls.add(urllib.parse.urljoin(URL, u))
    for m in re.finditer(r'https?://[^"\'<> ]+\.(?:jpg|jpeg|png|webp)(?:\?[^"\'<> ]*)?', page, re.I):
        image_urls.add(html.unescape(m.group(0)))
    image_urls = sorted(image_urls)

    handout_img = Image.open(HANDOUT).convert("RGB")
    handout_hash = img_hash(handout_img)
    records = []
    thumbs = []
    for i, u in enumerate(image_urls, 1):
        rec = {"idx": i, "url": u}
        try:
            data = fetch(u)
            suffix = Path(urllib.parse.urlparse(u).path).suffix.lower() or ".img"
            path = OUT / f"asset_{i:02d}{suffix}"
            path.write_bytes(data)
            rec["saved"] = path.name
            rec["bytes"] = len(data)
            rec["sha256"] = hashlib.sha256(data).hexdigest()
            img = Image.open(io.BytesIO(data)).convert("RGB")
            rec["size"] = list(img.size)
            rec["ahash"] = img_hash(img)
            rec["hamming_to_handout"] = hamming_hex(handout_hash, rec["ahash"])
            rec["exif"] = exif_summary(Image.open(io.BytesIO(data)))
            thumb = img.copy()
            thumb.thumbnail((360, 220))
            canvas = Image.new("RGB", (360, 260), "white")
            canvas.paste(thumb, ((360 - thumb.width) // 2, 24))
            d = ImageDraw.Draw(canvas)
            d.text((6, 6), f"{i:02d} ham={rec['hamming_to_handout']} {img.size[0]}x{img.size[1]}", fill=(0, 0, 0))
            thumbs.append(canvas)
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
        records.append(rec)

    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 360, rows * 260), "white")
    for idx, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((idx % cols) * 360, (idx // cols) * 260))
    sheet.save(OUT / "contact_sheet.jpg", quality=90)

    (OUT / "assets.json").write_text(json.dumps(records, ensure_ascii=False, indent=2))
    print(f"assets={len(records)} handout_ahash={handout_hash}")
    for rec in sorted(records, key=lambda r: r.get("hamming_to_handout", 999))[:12]:
        print(
            f"{rec['idx']:02d} ham={rec.get('hamming_to_handout')} size={rec.get('size')} "
            f"saved={rec.get('saved')} exif_keys={list(rec.get('exif', {}).keys())} url={rec['url']}"
        )
    print(OUT / "contact_sheet.jpg")
    print(OUT / "assets.json")


if __name__ == "__main__":
    main()
