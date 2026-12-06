#!/usr/bin/env python3
import html
import json
import os
import re
import textwrap
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


BASE = "https://sapporo-chokoku.jp/digital-sculpture/"
OUT = Path(__file__).resolve().parent / "sculpture_db"
OUT.mkdir(parents=True, exist_ok=True)


def fetch(url, data=None):
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": "Mozilla/5.0 CTF OSINT scraper"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def post(path, params):
    return fetch(BASE + path, urllib.parse.urlencode(params).encode()).decode("utf-8", "replace")


def clean(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", "", s))).strip()


def parse_results(result_html):
    rows = []
    pattern = re.compile(
        r"name='scode' value='(?P<scode>\d+)'.*?<button[^>]*>(?P<name>.*?)</button>"
        r"</td></form><td>(?P<artist>.*?)</td><td>(?P<region>.*?)</td><td>(?P<subpref>.*?)</td>"
        r"<td>(?P<city>.*?)</td><td>(?P<material>.*?)</td>",
        re.S,
    )
    for m in pattern.finditer(result_html):
        rows.append({k: clean(v) for k, v in m.groupdict().items()})
    return rows


def parse_detail(detail_html):
    img_match = re.search(r"<img src='([^']+)'", detail_html)
    img_url = img_match.group(1) if img_match else None
    fields = {}
    for key in ["作品番号", "作品名", "彫刻家名", "地域", "設置場所", "設置環境", "素材", "サイズ"]:
        m = re.search(rf"\[{key}\]\s*(.*?)(?:<br>|\n|<form|$)", detail_html, re.S)
        if m:
            fields[key] = clean(m.group(1))
    return fields, img_url


def download_image(url, dest):
    raw = fetch(url)
    dest.write_bytes(raw)
    return dest


def make_sheet(records):
    thumbs = []
    cell_w, cell_h = 300, 260
    for rec in records:
        img_path = rec.get("image_path")
        if not img_path:
            continue
        try:
            im = Image.open(img_path).convert("RGB")
        except Exception:
            continue
        im.thumbnail((cell_w, 170), Image.LANCZOS)
        tile = Image.new("RGB", (cell_w, cell_h), "white")
        tile.paste(im, ((cell_w - im.width) // 2, 8))
        draw = ImageDraw.Draw(tile)
        label = f"{rec['scode']} {rec['name']}\n{rec['artist']}\n{rec.get('place','')}\n{rec['material']}"
        y = 185
        for line in textwrap.wrap(label, width=28)[:4]:
            draw.text((8, y), line, fill=(0, 0, 0))
            y += 16
        thumbs.append(tile)
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), "white")
    for i, tile in enumerate(thumbs):
        sheet.paste(tile, ((i % cols) * cell_w, (i // cols) * cell_h))
    sheet.save(OUT / "nakasatsunai_sculptures_contact_sheet.jpg", quality=92)


def main():
    result = post("result.php", {"sc_name": "", "cr_name": "", "city": "中札内村", "material": ""})
    (OUT / "result_nakasatsunai.html").write_text(result, encoding="utf-8")
    rows = parse_results(result)
    records = []
    for row in rows:
        scode = row["scode"]
        detail = post("scpage.php", {"scode": scode})
        (OUT / f"{scode}.html").write_text(detail, encoding="utf-8")
        fields, img_url = parse_detail(detail)
        rec = {
            **row,
            "place": fields.get("設置場所", ""),
            "environment": fields.get("設置環境", ""),
            "image_url": img_url,
        }
        if img_url:
            suffix = os.path.splitext(urllib.parse.urlparse(img_url).path)[1] or ".jpg"
            img_path = OUT / f"{scode}{suffix}"
            try:
                download_image(img_url, img_path)
                rec["image_path"] = str(img_path)
            except Exception as e:
                rec["image_error"] = repr(e)
        records.append(rec)
    (OUT / "nakasatsunai_sculptures.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    make_sheet(records)
    print(f"records={len(records)}")
    for rec in records:
        hay = " ".join([rec["name"], rec["artist"], rec["material"], rec.get("place", "")])
        if any(term in hay.lower() for term in ["memory", "モニュメント", "石", "gate", "passione", "heart"]):
            print(f"{rec['scode']}: {rec['name']} | {rec['artist']} | {rec['material']} | {rec.get('place','')}")
    print(f"contact_sheet={OUT / 'nakasatsunai_sculptures_contact_sheet.jpg'}")


if __name__ == "__main__":
    main()
