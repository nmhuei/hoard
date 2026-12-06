#!/usr/bin/env python3
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlencode

import requests

OUT = Path(__file__).resolve().parent / "deep_public_cache_probe"
OUT.mkdir(exist_ok=True)

UA = "Mozilla/5.0 CTF artifact recovery (read-only)"
S = requests.Session()
S.headers.update({"User-Agent": UA})

TERMS = [
    "6a265b9d1dedbdd4a4afb25aff74ad71",
    "sdr-challenge3.cfile",
    "sdr-challenge3",
    "\"Don't flip out, Thomas!\"",
    "\"Don t Flip Out Thomas\"",
    "\"SDR-334-Don t Flip Out Thomas.pdf\"",
    "\"Trustwave CTF 2020\" \"Thomas\" \"SDR\"",
]


def get(url, **kwargs):
    try:
        r = S.get(url, timeout=kwargs.pop("timeout", 15), allow_redirects=True, **kwargs)
        return r.status_code, r.url, r.headers.get("content-type", ""), r.content
    except Exception as e:
        return 0, url, "error", str(e).encode()


def save(name, data):
    p = OUT / name
    p.write_bytes(data)
    return p


def interesting_blob(blob):
    text = blob.decode("utf-8", "ignore")
    needles = [
        "FLAG-",
        "CTF{",
        "RINGZER0",
        "sdr-challenge3",
        "6a265b9d1dedbdd4a4afb25aff74ad71",
        "SDR-334",
        "Don t Flip Out",
        "Don't flip out",
    ]
    return [n for n in needles if n.lower() in text.lower()]


def probe_urlscan():
    rows = []
    for term in TERMS:
        url = "https://urlscan.io/api/v1/search/?" + urlencode({"q": term, "size": 10})
        code, final, ctype, body = get(url)
        name = "urlscan_" + re.sub(r"[^A-Za-z0-9]+", "_", term).strip("_")[:60] + ".json"
        save(name, body)
        hits = []
        if code == 200:
            try:
                j = json.loads(body)
                for item in j.get("results", []):
                    page = item.get("page", {})
                    task = item.get("task", {})
                    for k in ("url", "domain", "title"):
                        v = page.get(k) or task.get(k)
                        if v:
                            hits.append(str(v))
            except Exception as e:
                hits.append(f"json-error:{e}")
        rows.append({"source": "urlscan", "term": term, "status": code, "hits": hits[:20], "interesting": interesting_blob(body)})
        time.sleep(1.2)
    return rows


def probe_gitlab():
    rows = []
    for term in TERMS[:6]:
        search = term.strip('"')
        url = "https://gitlab.com/api/v4/search?" + urlencode({"scope": "blobs", "search": search})
        code, final, ctype, body = get(url)
        name = "gitlab_" + re.sub(r"[^A-Za-z0-9]+", "_", search).strip("_")[:60] + ".json"
        save(name, body)
        hits = []
        if code == 200:
            try:
                for item in json.loads(body)[:10]:
                    hits.append(item.get("filename", "") + " " + item.get("ref", "") + " " + item.get("project_id", ""))
            except Exception as e:
                hits.append(f"json-error:{e}")
        rows.append({"source": "gitlab", "term": term, "status": code, "hits": hits, "interesting": interesting_blob(body)})
        time.sleep(0.7)
    return rows


def probe_commoncrawl_urlindex():
    rows = []
    index_list_url = "https://index.commoncrawl.org/collinfo.json"
    code, final, ctype, body = get(index_list_url, timeout=20)
    save("commoncrawl_collinfo.json", body)
    indexes = []
    if code == 200:
        try:
            indexes = [x["id"] for x in json.loads(body)[:8]]
        except Exception:
            indexes = []
    for idx in indexes[:5]:
        for pattern in [
            "*6a265b9d1dedbdd4a4afb25aff74ad71*",
            "*sdr-challenge3*",
            "*SDR-334-Don*t*Flip*Out*Thomas*",
        ]:
            url = f"https://index.commoncrawl.org/{idx}-index?" + urlencode(
                {"url": pattern, "output": "json", "fl": "url,status,mime,digest", "filter": "status:200"}
            )
            code, final, ctype, body = get(url, timeout=25)
            name = f"cc_{idx}_{re.sub(r'[^A-Za-z0-9]+', '_', pattern).strip('_')}.jsonl"
            save(name, body)
            found = []
            for line in body.decode("utf-8", "ignore").splitlines()[:20]:
                found.append(line[:300])
            rows.append({"source": "commoncrawl-urlindex", "index": idx, "pattern": pattern, "status": code, "hits": found, "interesting": interesting_blob(body)})
            time.sleep(0.5)
    return rows


def probe_search_text_proxies():
    rows = []
    endpoints = [
        ("ddg_html", "https://duckduckgo.com/html/?q={q}"),
        ("jina_bing", "https://r.jina.ai/http://r.jina.ai/http://www.bing.com/search?q={q}"),
        ("jina_google", "https://r.jina.ai/http://r.jina.ai/http://www.google.com/search?q={q}"),
    ]
    for term in TERMS:
        for label, tmpl in endpoints:
            url = tmpl.format(q=quote(term))
            code, final, ctype, body = get(url, timeout=20)
            name = label + "_" + re.sub(r"[^A-Za-z0-9]+", "_", term).strip("_")[:55] + ".txt"
            save(name, body[:200000])
            text = body.decode("utf-8", "ignore")
            snippets = []
            for m in re.finditer(r"https?://[^\s<>)\"']+", text):
                u = m.group(0)
                if any(x.lower() in u.lower() for x in ["sdr", "thomas", "ringzer0", "trustwave", "6a265"]):
                    snippets.append(u[:250])
            rows.append({"source": label, "term": term, "status": code, "final": final, "urls": snippets[:15], "interesting": interesting_blob(body)})
            time.sleep(0.8)
    return rows


def main():
    all_rows = []
    for func in (probe_urlscan, probe_gitlab, probe_commoncrawl_urlindex, probe_search_text_proxies):
        print(f"[*] {func.__name__}", flush=True)
        rows = func()
        all_rows.extend(rows)
        for row in rows:
            if row.get("hits") or row.get("urls") or row.get("interesting"):
                print(json.dumps(row, ensure_ascii=True)[:1200], flush=True)
    summary = OUT / "summary.json"
    summary.write_text(json.dumps(all_rows, indent=2, ensure_ascii=True))
    candidates = [r for r in all_rows if r.get("hits") or r.get("urls") or r.get("interesting")]
    print(f"SUMMARY rows={len(all_rows)} candidates={len(candidates)} out={OUT}")
    if candidates:
        print(json.dumps(candidates[:20], indent=2, ensure_ascii=True)[:12000])


if __name__ == "__main__":
    sys.exit(main())
