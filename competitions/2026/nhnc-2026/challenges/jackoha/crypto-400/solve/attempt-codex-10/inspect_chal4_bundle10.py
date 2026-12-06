#!/usr/bin/env python3
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen


BASE = "http://chal4.teagod.tech:6767/"
OUTDIR = Path(__file__).resolve().parent / "chal4_bundle10"
OUTDIR.mkdir(exist_ok=True)


def safe_name(url: str) -> str:
    p = urlparse(url)
    name = (p.path.strip("/") or "index").replace("/", "__")
    if p.query:
        name += "__q_" + hashlib.sha256(p.query.encode()).hexdigest()[:12]
    return re.sub(r"[^A-Za-z0-9_.-]", "_", name)


def fetch(url: str):
    req = Request(url, headers={"User-Agent": "attempt-codex-10 bundle inspector"})
    with urlopen(req, timeout=30) as r:
        body = r.read()
        status = r.status
        headers = r.headers
    fn = OUTDIR / safe_name(url)
    fn.write_bytes(body)
    return {
        "url": url,
        "status": status,
        "ctype": headers.get("content-type", ""),
        "len": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
        "file": str(fn.relative_to(Path(__file__).resolve().parent)),
        "text": body.decode("utf-8", errors="replace"),
    }


def main():
    seen = set()
    queue = [BASE]
    records = []

    while queue and len(records) < 40:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            rec = fetch(url)
        except Exception as e:
            records.append({"url": url, "error": repr(e)})
            continue
        records.append({k: v for k, v in rec.items() if k != "text"})

        text = rec["text"]
        for pat in [
            r'''(?:src|href)=["']([^"']+)["']''',
            r'''import\(["']([^"']+)["']\)''',
        ]:
            for m in re.finditer(pat, text):
                nxt = urljoin(url, m.group(1))
                if urlparse(nxt).netloc == urlparse(BASE).netloc:
                    path = urlparse(nxt).path
                    if any(path.endswith(ext) for ext in [".js", ".css", ".map", ".json", ".ico", ".png", ".svg"]):
                        queue.append(nxt)

    searchable = []
    for rec in records:
        if "file" not in rec:
            continue
        p = Path(__file__).resolve().parent / rec["file"]
        data = p.read_text(errors="replace")
        for m in re.finditer(r'''(?:"|')((?:/api/|api/|ws://|wss://|http://|https://)[^"']{1,180})(?:"|')''', data):
            searchable.append({"file": rec["file"], "kind": "urlish", "value": m.group(1)})
        for word in ["solve", "flag", "history", "status", "result", "query", "timeout", "websocket", "EventSource", "SSE", "poll"]:
            for m in re.finditer(re.escape(word), data, flags=re.I):
                lo = max(0, m.start() - 120)
                hi = min(len(data), m.end() + 180)
                searchable.append({
                    "file": rec["file"],
                    "kind": "context",
                    "word": word,
                    "context": re.sub(r"\s+", " ", data[lo:hi])[:420],
                })

    report = {
        "base": BASE,
        "records": records,
        "interesting": searchable[:500],
        "interesting_count": len(searchable),
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print("BUNDLE10_RECORDS", len(records))
    for rec in records:
        if "file" in rec:
            print("FETCH", rec["status"], rec["len"], rec["file"], rec["sha256"][:16], rec["ctype"])
        else:
            print("ERR", rec["url"], rec.get("error"))
    print("BUNDLE10_INTERESTING", len(searchable))
    for item in searchable[:80]:
        if item["kind"] == "urlish":
            print("URLISH", item["file"], item["value"])
        else:
            print("CTX", item["file"], item["word"], item["context"])


if __name__ == "__main__":
    sys.exit(main())
