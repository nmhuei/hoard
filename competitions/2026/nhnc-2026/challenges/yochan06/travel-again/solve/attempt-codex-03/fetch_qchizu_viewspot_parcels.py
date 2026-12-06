#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path


BASE = Path(__file__).resolve().parent
OUT = BASE / "qchizu_viewspots"
OUT.mkdir(exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

TARGETS = [
    {
        "name": "viewspot_shinsatsunai",
        "label": "ビュースポット新札内",
        "town": "東戸蔦東５線",
        "parcel": "182-8",
        "indexed_address": "北海道河西郡中札内村東戸蔦東5線182-8",
    },
    {
        "name": "viewspot_higashitotsuta",
        "label": "ビュースポット東戸蔦",
        "town": "東戸蔦東６線",
        "parcel": "142-5",
        "indexed_address": "北海道河西郡中札内村東戸蔦東6線142-5",
    },
]


def fetch(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        enc = r.headers.get_content_charset() or "utf-8"
    return data.decode(enc, "replace")


def qchizu_url(town: str) -> str:
    parts = ["北海道", "河西郡中札内村", town]
    return "https://qchizu.jp/data/addresses/pages/" + "/".join(urllib.parse.quote(p) for p in parts) + "/"


def save(name: str, text: str) -> Path:
    path = OUT / name
    path.write_text(text, encoding="utf-8")
    return path


def strip_tags(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def extract_links(page: str) -> list[dict]:
    links = []
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', page, re.S | re.I):
        attrs, body = m.group(1), m.group(2)
        hm = re.search(r'href=["\']([^"\']+)["\']', attrs)
        if not hm:
            continue
        links.append({"href": html.unescape(hm.group(1)), "text": strip_tags(body)})
    return links


def extract_coords(text: str) -> list[dict]:
    coords: list[dict] = []
    patterns = [
        ("lat_lon_words", r"(?:緯度|lat(?:itude)?)[^0-9-]{0,40}(-?\d{1,3}\.\d+).*?(?:経度|lon(?:gitude)?)[^0-9-]{0,40}(-?\d{1,3}\.\d+)"),
        ("lon_lat_geojson", r"\[\s*(14[0-9]\.\d+)\s*,\s*(4[0-9]\.\d+)\s*\]"),
        ("lat_lon_pair", r"(4[0-9]\.\d{4,})\s*,\s*(14[0-9]\.\d{4,})"),
        ("query_ll", r"(?:ll|q|center|latlng|coordinates)=([^&\"'>]+)"),
    ]
    for kind, pat in patterns:
        for m in re.finditer(pat, text, re.I | re.S):
            if kind == "query_ll":
                val = urllib.parse.unquote_plus(m.group(1))
                nums = re.findall(r"-?\d{1,3}\.\d+", val)
                if len(nums) < 2:
                    continue
                a, b = map(float, nums[:2])
                if 40 <= a <= 46 and 139 <= b <= 146:
                    lat, lon = a, b
                elif 139 <= a <= 146 and 40 <= b <= 46:
                    lat, lon = b, a
                else:
                    continue
            elif kind == "lon_lat_geojson":
                lon, lat = float(m.group(1)), float(m.group(2))
            else:
                lat, lon = float(m.group(1)), float(m.group(2))
            if 40 <= lat <= 46 and 139 <= lon <= 146:
                item = {"kind": kind, "lat": lat, "lon": lon}
                if item not in coords:
                    coords.append(item)
    return coords


def row_for_parcel(page: str, parcel: str) -> str | None:
    rows = re.findall(r"<tr\b.*?</tr>", page, flags=re.S | re.I)
    for row in rows:
        if re.search(rf"(?<!\d){re.escape(parcel)}(?!\d)", strip_tags(row)):
            return row
    # Qchizu can render table rows as plain text in some mirrors; keep nearby context.
    idx = page.find(parcel)
    if idx >= 0:
        return page[max(0, idx - 600) : idx + 1200]
    return None


def row_attrs(row: str | None) -> dict:
    if not row:
        return {}
    m = re.search(r"<tr\b([^>]*)>", row, flags=re.S | re.I)
    if not m:
        return {}
    attrs = {}
    for am in re.finditer(r'\b(data-[\w-]+|id|class)=["\']([^"\']*)["\']', m.group(1)):
        attrs[am.group(1)] = html.unescape(am.group(2))
    return attrs


def inspect_target(target: dict) -> dict:
    url = qchizu_url(target["town"])
    page = fetch(url)
    save(f"{target['name']}_qchizu.html", page)

    result = {
        "name": target["name"],
        "label": target["label"],
        "indexed_address": target["indexed_address"],
        "qchizu_url": url,
        "town": target["town"],
        "parcel": target["parcel"],
        "representative_coords": extract_coords(page),
        "row_text": None,
        "row_attrs": {},
        "row_coords": [],
        "row_links": [],
        "linked_pages": [],
    }

    row = row_for_parcel(page, target["parcel"])
    if row:
        result["row_text"] = strip_tags(row)
        attrs = row_attrs(row)
        result["row_attrs"] = attrs
        if attrs.get("data-lat") and attrs.get("data-lng"):
            result["row_coords"].append(
                {
                    "kind": "qchizu_row_data_attrs",
                    "lat": float(attrs["data-lat"]),
                    "lon": float(attrs["data-lng"]),
                }
            )
        links = extract_links(row)
        page_base = url
        for link in links:
            abs_url = urllib.parse.urljoin(page_base, link["href"])
            link["absolute_url"] = abs_url
            result["row_links"].append(link)
            if link["text"] == "地図あり" or "map" in abs_url.lower() or "地図" in link["text"]:
                try:
                    linked = fetch(abs_url)
                    fname = f"{target['name']}_linked_{len(result['linked_pages']):02d}.html"
                    save(fname, linked)
                    result["linked_pages"].append(
                        {
                            "url": abs_url,
                            "file": fname,
                            "coords": extract_coords(linked),
                            "title_text": strip_tags(linked[:3000]),
                        }
                    )
                    time.sleep(0.2)
                except Exception as e:
                    result["linked_pages"].append({"url": abs_url, "error": repr(e)})
    return result


def main() -> None:
    results = []
    for target in TARGETS:
        print(f"fetching {target['label']} {target['indexed_address']}")
        results.append(inspect_target(target))
    save("viewspot_qchizu_results.json", json.dumps(results, ensure_ascii=False, indent=2))

    for r in results:
        print(f"\n== {r['label']} ==")
        print(f"address: {r['indexed_address']}")
        print(f"qchizu: {r['qchizu_url']}")
        print(f"representative_coords: {r['representative_coords'][:5]}")
        print(f"row: {r['row_text']}")
        print(f"row_coords: {r['row_coords']}")
        for link in r["row_links"]:
            print(f"row_link: text={link['text']!r} url={link['absolute_url']}")
        for lp in r["linked_pages"]:
            print(f"linked_page: {lp.get('url')} coords={lp.get('coords')} error={lp.get('error')}")
    print(f"\nsaved={OUT / 'viewspot_qchizu_results.json'}")


if __name__ == "__main__":
    main()
