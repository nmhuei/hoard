#!/usr/bin/env python3
import json
import re
import urllib.parse
import urllib.request

TARGETS = [
    "http://challenges.ringzer0ctf.com:10085/",
    "http://challenges.ringzer0ctf.com:10085/index.php",
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-repro/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for target in TARGETS:
        cdx = "https://web.archive.org/cdx?url=" + urllib.parse.quote(target, safe="") + "&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest"
        print("===", target, "===")
        try:
            text = get(cdx)
            print(text[:2000])
            rows = json.loads(text)
        except Exception as e:
            print("CDX_ERROR", repr(e))
            continue
        for row in rows[1:6]:
            ts = row[0]
            snap = f"https://web.archive.org/web/{ts}id_/{target}"
            try:
                body = get(snap)
                print("--- snap", ts, "len", len(body))
                print(body[:1500])
                print("flags", re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", body))
            except Exception as e:
                print("SNAP_ERROR", ts, repr(e))


if __name__ == "__main__":
    main()
