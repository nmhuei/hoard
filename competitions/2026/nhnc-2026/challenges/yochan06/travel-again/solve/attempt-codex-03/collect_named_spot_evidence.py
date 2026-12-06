#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


BASE = Path(__file__).resolve().parent
OUT = BASE / "web_evidence"
OUT.mkdir(exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

QUERIES = [
    "ビュースポット新札内 東戸蔦東5線182-8",
    "View Spot Shinsatsunai Higashitotsuta East 5 line 182-8",
    "中札内 日高山脈 ビュースポット 新札内 東5線",
    "Nakasatsunai Hidaka mountain viewpoint map Shinsatsunai",
    "arched roof barn snow field Hidaka mountains Nakasatsunai",
]

SOURCES = {
    "tourism_viewpoint_map_page": "https://kankou-nakasatsunai.com/information/information-4884/",
    "viewpoint_map_front_pdf": "https://kankou-nakasatsunai.com/system/wp-content/uploads/N_hidakamap_naka09out-1.pdf",
    "viewpoint_map_inside_pdf": "https://kankou-nakasatsunai.com/system/wp-content/uploads/N_hidakamap_omote07out_compressed-1.pdf",
    "mapion_higashitotsuta_e5": "https://www.mapion.co.jp/address/01638/78/",
    "google_maps_shortlink_from_search": "https://maps.app.goo.gl/eo5xCUQxD74RGeTQA",
}


def fetch(url: str, timeout: int = 30) -> tuple[str, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
        data = r.read()
        final_url = r.geturl()
        content_type = r.headers.get("content-type", "")
    return final_url, data, content_type


def safe_name(text: str) -> str:
    text = re.sub(r"[^A-Za-z0-9_.-]+", "_", text)
    return text.strip("_")[:120] or "item"


def duckduckgo_html(query: str) -> dict:
    url = "https://duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    final_url, data, content_type = fetch(url)
    text = data.decode("utf-8", "replace")
    (OUT / f"search_{safe_name(query)}.html").write_text(text)
    results = []
    for block in re.findall(r'<a rel="nofollow" class="result__a" href="(.*?)".*?>(.*?)</a>', text, re.S):
        href = html.unescape(block[0])
        title = re.sub("<.*?>", "", block[1])
        title = html.unescape(re.sub(r"\s+", " ", title)).strip()
        snippet = ""
        m = re.search(r'class="result__snippet".*?>(.*?)</a>', text[text.find(block[0]) :], re.S)
        if m:
            snippet = html.unescape(re.sub("<.*?>", "", m.group(1)))
            snippet = re.sub(r"\s+", " ", snippet).strip()
        results.append({"title": title, "url": href, "snippet": snippet})
        if len(results) >= 8:
            break
    return {"query": query, "url": final_url, "content_type": content_type, "results": results}


def parse_coords(text: str) -> list[dict]:
    hits = []
    patterns = [
        ("js_lat_lon", r"let\s+lat\s*=\s*(-?\d+\.\d+)\s*;\s*let\s+lon\s*=\s*(-?\d+\.\d+)"),
        ("at_lat_lon", r"@(-?\d+\.\d+),(-?\d+\.\d+),"),
        ("ll_param", r"[?&]ll=(-?\d+\.\d+),(-?\d+\.\d+)"),
        ("query_pair", r"(-?\d+\.\d{4,})\s*,\s*(-?\d+\.\d{4,})"),
    ]
    seen = set()
    for kind, pat in patterns:
        for m in re.finditer(pat, text):
            lat, lon = float(m.group(1)), float(m.group(2))
            if not (40.0 <= lat <= 46.0 and 139.0 <= lon <= 146.0):
                continue
            key = (round(lat, 8), round(lon, 8), kind)
            if key in seen:
                continue
            seen.add(key)
            hits.append({"kind": kind, "lat": lat, "lon": lon})
    return hits


def download_sources() -> list[dict]:
    records = []
    for name, url in SOURCES.items():
        rec = {"name": name, "url": url}
        try:
            final_url, data, content_type = fetch(url)
            rec.update({"final_url": final_url, "bytes": len(data), "content_type": content_type})
            suffix = ".pdf" if "pdf" in content_type or url.endswith(".pdf") else ".html"
            path = OUT / f"{name}{suffix}"
            path.write_bytes(data)
            rec["saved"] = str(path.relative_to(BASE))
            if suffix == ".html":
                text = data.decode("utf-8", "replace")
                rec["coord_hits"] = parse_coords(text + "\n" + final_url)
                rec["mentions"] = {
                    "viewspot_shinsatsunai": "ビュースポット新札内" in text,
                    "higashitotsuta_e5_182_8": "東戸蔦東5線182-8" in text or "東戸蔦東５線182-8" in text,
                    "hidaka": "日高山脈" in text,
                }
            else:
                rec["coord_hits"] = parse_coords(final_url)
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
        records.append(rec)
    return records


def nominatim(query: str) -> list[dict]:
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(
        {"q": query, "format": "jsonv2", "limit": 5, "addressdetails": 1}
    )
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-osint-travel-again/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    (OUT / "nominatim_address.json").write_bytes(data)
    return json.loads(data.decode("utf-8", "replace"))


def main() -> None:
    search_records = []
    for q in QUERIES:
        try:
            search_records.append(duckduckgo_html(q))
        except Exception as e:
            search_records.append({"query": q, "error": f"{type(e).__name__}: {e}"})

    source_records = download_sources()
    geocode_records = {}
    for query in [
        "北海道河西郡中札内村東戸蔦東5線182-8",
        "北海道河西郡中札内村東戸蔦東5線",
        "View Spot Shinsatsunai, Nakasatsunai, Hokkaido",
    ]:
        try:
            geocode_records[query] = nominatim(query)
        except Exception as e:
            geocode_records[query] = {"error": f"{type(e).__name__}: {e}"}

    summary = {
        "queries": QUERIES,
        "search_records": search_records,
        "source_records": source_records,
        "geocode_records": geocode_records,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))

    print("SEARCH HITS")
    for sr in search_records:
        print(f"query={sr.get('query')}")
        for r in sr.get("results", [])[:4]:
            print(f"  - {r['title']} | {r['url']}")
            if r.get("snippet"):
                print(f"    {r['snippet'][:240]}")
        if sr.get("error"):
            print(f"  error={sr['error']}")

    print("\nSOURCE COORDS")
    for rec in source_records:
        print(f"{rec['name']} saved={rec.get('saved')} final={rec.get('final_url')}")
        if rec.get("coord_hits"):
            for hit in rec["coord_hits"]:
                print(f"  {hit['kind']}: {hit['lat']:.8f},{hit['lon']:.8f}")
        if rec.get("mentions"):
            print(f"  mentions={rec['mentions']}")
        if rec.get("error"):
            print(f"  error={rec['error']}")

    print("\nNOMINATIM")
    for q, results in geocode_records.items():
        print(f"query={q}")
        if isinstance(results, dict) and results.get("error"):
            print(f"  error={results['error']}")
            continue
        for item in results[:3]:
            print(f"  {item.get('lat')},{item.get('lon')} {item.get('display_name')}")


if __name__ == "__main__":
    main()
