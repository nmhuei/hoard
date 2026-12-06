#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request

targets = [
    "https://ringzer0ctf.com/challenges/181",
    "https://ringzer0ctf.com/files/5925aa85f2884be6e84cda12342d4d2b",
    "https://ringzer0ctf.com/files/5925aa85f2884be6e84cda12342d4d2b.zip",
    "https://ringzer0ctf.com/download/5925aa85f2884be6e84cda12342d4d2b",
]

for target in targets:
    print(f"=== {target} ===", flush=True)
    url = "https://web.archive.org/cdx?output=json&fl=timestamp,original,statuscode,mimetype,digest,length&filter=statuscode:200&url=" + urllib.parse.quote(target, safe="")
    try:
        with urllib.request.urlopen(url, timeout=6) as r:
            body = r.read()
        print(body[:4000].decode("utf-8", "replace"), flush=True)
        try:
            rows = json.loads(body)
        except Exception:
            rows = []
        if len(rows) > 1:
            ts, orig, *_ = rows[-1]
            replay = f"https://web.archive.org/web/{ts}id_/{orig}"
            print("latest_replay", replay, flush=True)
            with urllib.request.urlopen(replay, timeout=6) as r:
                sample = r.read(300)
            print("sample", sample[:300], flush=True)
    except Exception as exc:
        print("error", repr(exc), flush=True)
