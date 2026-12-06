#!/usr/bin/env python3
import json
import re
import subprocess
import urllib.request

BASE = "https://ringzer0ctf.com"

def get_json(path):
    p = subprocess.run(
        ["curl", "-4", "-fsSL", "--max-time", "8", "-A", "ctf-metadata-recon/1.0", BASE + path],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or f"curl rc={p.returncode}")
    return json.loads(p.stdout)

def main():
    # Category id is not trusted from local notes; discover by scanning public API categories.
    cats = get_json("/api/categories")
    print("categories ok", flush=True)
    ns = []
    for c in cats.get("categories", cats if isinstance(cats, list) else []):
        text = json.dumps(c)
        if "NorthSec 2026" in text:
            ns.append(c)
    print("NorthSec 2026 category candidates:", flush=True)
    for c in ns:
        print(json.dumps(c, ensure_ascii=False), flush=True)

    # Public all-challenge endpoint names vary; try documented and likely forms.
    endpoints = [
        "/api/challenges",
        "/api/challenge/list",
        "/api/challenges/list",
        "/api/categories/challenges",
    ]
    all_objs = []
    for ep in endpoints:
        try:
            obj = get_json(ep)
        except Exception as e:
            print(f"{ep}: ERR {type(e).__name__}: {e}", flush=True)
            continue
        print(f"{ep}: keys={list(obj) if isinstance(obj, dict) else type(obj).__name__}", flush=True)
        all_objs.append((ep, obj))

    # Fallback: brute force documented info for likely RingZer0 ids around the 2026 category.
    rows = []
    for cid in range(405, 431):
        try:
            obj = get_json(f"/api/challenge/info/{cid}")
        except Exception:
            continue
        if not obj.get("success"):
            continue
        ch = obj.get("challenge", obj)
        blob = json.dumps(ch, ensure_ascii=False)
        if "NorthSec 2026" in blob or cid in range(405, 431):
            title = ch.get("title") or ch.get("name")
            cat = ch.get("category") or ch.get("categoryTitle")
            pts = ch.get("points")
            solves = ch.get("numberOfSolves")
            tracks = re.findall(r"spawn2pwn\s+spawn\s+(\d+)", blob, flags=re.I)
            rows.append((cid, title, cat, pts, solves, tracks, blob[:300]))
    print("\nchallenge info rows:", flush=True)
    for row in rows:
        print(json.dumps({
            "id": row[0], "title": row[1], "category": row[2],
            "points": row[3], "solves": row[4], "tracks": row[5],
            "head": row[6],
        }, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
