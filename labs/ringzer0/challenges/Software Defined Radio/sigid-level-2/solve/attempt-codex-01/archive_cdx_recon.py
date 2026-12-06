#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request


TARGETS = [
    "ringzer0ctf.com/challenges/wu/137/*",
    "ringzer0ctf.com/files/58196f3e73a495996056d98ba70f230e*",
    "ringzer0ctf.com/download/58196f3e73a495996056d98ba70f230e*",
    "ringzer0ctf.com/d/58196f3e73a495996056d98ba70f230e*",
    "*sagefault-sigid2-all-ruby.rb*",
    "*writeup-RZ137-SigID2-madness.pdf*",
    "*Steganography-137-SigID*",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-archive-cdx-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for target in TARGETS:
        params = {
            "url": target,
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest,length",
            "filter": "statuscode:200",
            "collapse": "digest",
        }
        url = "https://web.archive.org/cdx" + "?" + urllib.parse.urlencode(params)
        print(f"=== CDX {target}")
        try:
            text = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print(text[:4000])
        try:
            rows = json.loads(text)
        except Exception:
            rows = []
        if len(rows) > 1:
            for row in rows[1:10]:
                ts, original = row[0], row[1]
                print("WAYBACK", f"https://web.archive.org/web/{ts}id_/{original}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
