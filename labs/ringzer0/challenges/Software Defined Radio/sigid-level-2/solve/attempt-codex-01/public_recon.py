#!/usr/bin/env python3
import json
import re
import sys
import urllib.request


URLS = [
    "https://api.github.com/repos/alirezaomidi/ctf/contents/ringzer0team/steganography",
    "https://raw.githubusercontent.com/alirezaomidi/ctf/master/ringzer0team/steganography/sig-id-level-1/README.md",
    "https://raw.githubusercontent.com/alirezaomidi/ctf/master/ringzer0team/steganography/sig-id-level-2/README.md",
    "https://ringzer0ctf.com/profile/14785/sagefault",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        body = r.read()
        ctype = r.headers.get("content-type", "")
    return ctype, body


def main():
    for url in URLS:
        print(f"=== URL {url}")
        try:
            ctype, body = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        text = body.decode("utf-8", "replace")
        print(f"TYPE {ctype} BYTES {len(body)}")
        for pat in [
            r"flag\s+is\s*:?\s*`?([A-Za-z0-9_{}-]{6,})`?",
            r"FLAG[-{][A-Za-z0-9_{}-]+",
            r"HINT FOR SIG ID LEVEL 2[^*<\\n]+",
            r"sagefault-sigid2-all-ruby\\.rb",
            r"sig-id-level-2",
        ]:
            hits = sorted(set(re.findall(pat, text, re.I)))
            if hits:
                print(f"PATTERN {pat}: {hits[:10]}")
        if "api.github.com" in url:
            data = json.loads(text)
            for item in data:
                print(f"TREE {item.get('name')} {item.get('type')} {item.get('html_url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
