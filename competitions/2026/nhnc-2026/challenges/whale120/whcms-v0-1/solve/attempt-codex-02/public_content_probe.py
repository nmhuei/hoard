#!/usr/bin/env python3
import argparse
import html
import json
import re
import sqlite3
import urllib.parse
import urllib.request
from pathlib import Path


def fetch(base, path):
    url = urllib.parse.urljoin(base.rstrip("/") + "/", path.lstrip("/"))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "codex-public-content/1.0"}), timeout=8) as r:
            raw = r.read()
            return {"status": r.status, "url": r.geturl(), "headers": dict(r.headers.items()), "body": raw.decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e), "url": url}


def textify(s):
    s = re.sub(r"<!--(.*?)-->", r"\nCOMMENT:\1\n", s, flags=re.S)
    s = re.sub(r"<script\b.*?</script>", "\n", s, flags=re.S | re.I)
    s = re.sub(r"<style\b.*?</style>", "\n", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", "\n", s)
    s = html.unescape(s)
    return "\n".join(line.strip() for line in s.splitlines() if line.strip())


def local_posts(db_path):
    if not db_path or not Path(db_path).exists():
        return []
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute("select * from posts order by id")]
    con.close()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--db", default="work/docker-init-samples/run-2/data/whcms.sqlite")
    ap.add_argument("--out", default="public_content_probe.json")
    args = ap.parse_args()
    result = {"local_posts": local_posts(args.db), "live": []}
    if args.base:
        index = fetch(args.base, "/")
        result["live"].append({"path": "/", "response": index, "text": textify(index.get("body", ""))[:6000]})
        ids = sorted(set(re.findall(r'href=["\']/post/(\d+)["\']', index.get("body", ""))) | {"1", "2", "3", "4", "5"})
        for pid in ids:
            res = fetch(args.base, f"/post/{pid}")
            result["live"].append({"path": f"/post/{pid}", "response": res, "text": textify(res.get("body", ""))[:6000]})
    Path(args.out).write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print("local posts")
    for row in result["local_posts"]:
        print(row)
    if args.base:
        print("live text")
        for item in result["live"]:
            print("==", item["path"], item["response"].get("status", item["response"].get("error")))
            print(item["text"][:1000])


if __name__ == "__main__":
    main()
