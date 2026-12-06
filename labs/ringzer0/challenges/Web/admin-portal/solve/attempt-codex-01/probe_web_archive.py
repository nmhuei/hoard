#!/usr/bin/env python3
import json
import re
import urllib.parse
import urllib.request

TARGETS = [
    "https://ringzer0ctf.com/challenges/104",
    "http://ringzer0ctf.com/challenges/104",
    "https://ringzer0ctf.com/challenges/wu/104/?doc=6593",
    "http://ringzer0ctf.com/challenges/wu/104/?doc=6593",
]

def get(url, limit=500000):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-archive-probe"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read(limit)

for target in TARGETS:
    cdx = "https://web.archive.org/cdx?url=" + urllib.parse.quote(target, safe="") + "&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest"
    print("== CDX", target)
    try:
        _, _, data = get(cdx, 2000000)
        rows = json.loads(data.decode("utf-8", "replace"))
    except Exception as e:
        print("cdx_error", type(e).__name__, e)
        continue
    print("rows", len(rows) - 1 if rows else 0)
    for row in rows[1:15]:
        print("row", row)
    for row in rows[1:6]:
        ts, orig, status, mime, digest = row
        snap = f"https://web.archive.org/web/{ts}id_/{orig}"
        print("-- SNAP", snap)
        try:
            final, ctype, body = get(snap)
        except Exception as e:
            print("snap_error", type(e).__name__, e)
            continue
        text = body.decode("latin1", "ignore")
        print("final", final, "ctype", ctype, "len", len(body), "prefix", body[:16])
        for pat in [r"FLAG-[A-Za-z0-9_{}:;,.@#$%^&*+=/\-]+", r"Admin Portal", r"Username", r"Password", r"RZTOC-l104", r"<form"]:
            m = re.search(pat, text, re.I)
            if m:
                s = max(0, m.start() - 200)
                e = min(len(text), m.end() + 400)
                print("match", pat, repr(text[s:e]))
