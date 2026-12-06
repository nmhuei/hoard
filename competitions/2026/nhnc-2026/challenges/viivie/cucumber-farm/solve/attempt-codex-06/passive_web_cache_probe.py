#!/usr/bin/env python3
import gzip
import json
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request


HERE = Path(__file__).resolve().parent
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

URL_PATTERNS = [
    "chal3.teagod.tech:8001/*",
    "*.chal3.teagod.tech:8001/*",
    "b722f3b52ca342aabdb6a6ba9c2ebe490.chal3.teagod.tech:8001/*",
    "0581bf3c71cb4601a2010860c8e3ba490.chal3.teagod.tech:8001/*",
    "truth.bahamut.com.tw/s01/202501/forum/47099/6a10a59affc2898f06f6fff7943c6091.GIF",
]

URLSCAN_QUERIES = [
    "domain:chal3.teagod.tech",
    "page.url:\"chal3.teagod.tech\"",
    "page.url:\"flag-cucumber\"",
    "page.url:\"cucumber-farm\"",
    "page.url:\"6a10a59affc2898f06f6fff7943c6091\"",
]


def stamp():
    return time.strftime("%Y%m%d-%H%M%S")


def fetch(url, headers=None, max_bytes=2000000):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-passive-cache-probe/1.0", "Accept": "application/json,text/plain,*/*", **(headers or {})})
    with urllib.request.urlopen(req, timeout=25) as resp:
        raw = resp.read(max_bytes)
        if resp.headers.get("Content-Encoding") == "gzip" or url.endswith(".gz"):
            try:
                raw = gzip.decompress(raw)
            except Exception:
                pass
        return getattr(resp, "status", None), dict(resp.headers.items()), raw.decode("utf-8", "replace")


def flags(text):
    return sorted(set(x for x in FLAG_RE.findall(text) if x != "NHNC{...}"))


def commoncrawl_indexes():
    try:
        status, headers, text = fetch("https://index.commoncrawl.org/collinfo.json")
        data = json.loads(text)
        return data[:5], ""
    except Exception as exc:
        return [], repr(exc)


def commoncrawl_query(index_id, pattern):
    url = "https://index.commoncrawl.org/%s-index?" % urllib.parse.quote(index_id)
    url += urllib.parse.urlencode({"url": pattern, "output": "json", "fl": "url,timestamp,status,mime,digest,length"})
    try:
        status, headers, text = fetch(url)
        rows = []
        for line in text.splitlines()[:100]:
            try:
                row = json.loads(line)
            except Exception:
                continue
            rows.append(row)
        return {"status": status, "rows": rows, "flags": flags(text)}
    except urllib.error.HTTPError as exc:
        body = exc.read(200000).decode("utf-8", "replace")
        return {"error": "HTTPError:%d" % exc.code, "rows": [], "flags": flags(body), "preview": body[:300]}
    except Exception as exc:
        return {"error": repr(exc), "rows": [], "flags": []}


def urlscan_query(query):
    url = "https://urlscan.io/api/v1/search/?" + urllib.parse.urlencode({"q": query, "size": "25"})
    try:
        status, headers, text = fetch(url)
        data = json.loads(text)
        rows = []
        for item in data.get("results", [])[:25]:
            page = item.get("page") or {}
            task = item.get("task") or {}
            rows.append(
                {
                    "time": task.get("time"),
                    "url": page.get("url"),
                    "domain": page.get("domain"),
                    "ip": page.get("ip"),
                    "result": item.get("result"),
                }
            )
        return {"status": status, "rows": rows, "flags": flags(text)}
    except urllib.error.HTTPError as exc:
        body = exc.read(200000).decode("utf-8", "replace")
        return {"error": "HTTPError:%d" % exc.code, "rows": [], "flags": flags(body), "preview": body[:300]}
    except Exception as exc:
        return {"error": repr(exc), "rows": [], "flags": []}


def main():
    outdir = HERE / "passive-web-cache-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    summary = {"commoncrawl": [], "urlscan": [], "flags": []}
    indexes, err = commoncrawl_indexes()
    summary["commoncrawl_index_error"] = err
    summary["commoncrawl_indexes"] = [{"id": x.get("id"), "name": x.get("name")} for x in indexes]
    for idx in indexes[:3]:
        index_id = idx.get("id")
        if not index_id:
            continue
        for pattern in URL_PATTERNS:
            rec = {"index": index_id, "pattern": pattern, **commoncrawl_query(index_id, pattern)}
            summary["flags"].extend(rec.get("flags") or [])
            summary["commoncrawl"].append(rec)
            time.sleep(0.25)
    for q in URLSCAN_QUERIES:
        rec = {"query": q, **urlscan_query(q)}
        summary["flags"].extend(rec.get("flags") or [])
        summary["urlscan"].append(rec)
        time.sleep(1.0)
    summary["flags"] = sorted(set(summary["flags"]))
    summary["nonempty"] = sum(1 for r in summary["commoncrawl"] + summary["urlscan"] if r.get("rows"))
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "nonempty": summary["nonempty"]}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
