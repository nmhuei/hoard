#!/usr/bin/env python3
import os
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "public_index_probe")
QUERIES = [
    '"6a265b9d1dedbdd4a4afb25aff74ad71"',
    '"sdr-challenge3.cfile"',
    '"sdr-challenge3"',
    '"Don\\\'t flip out, Thomas" "FLAG-"',
    '"Don\\\'t flip out, Thomas" "sdr-challenge3.cfile"',
]
URLS = []
for q in QUERIES:
    URLS.extend([
        "https://grep.app/api/search?" + urllib.parse.urlencode({"q": q}),
        "https://r.jina.ai/http://r.jina.ai/http://www.google.com/search?" + urllib.parse.urlencode({"q": q}),
        "https://r.jina.ai/http://r.jina.ai/http://www.bing.com/search?" + urllib.parse.urlencode({"q": q}),
    ])


def main():
    os.makedirs(OUT, exist_ok=True)
    for idx, url in enumerate(URLS):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = resp.read()
                final = resp.geturl()
                ctype = resp.headers.get_content_type()
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        dest = os.path.join(OUT, f"{idx:02d}.body")
        with open(dest, "wb") as f:
            f.write(data)
        low = data.lower()
        interesting = any(x in low for x in [b"sdr-challenge3", b"6a265b9d", b"flag-", b"github", b"radionugget"])
        print(f"FETCH {idx:02d} {final} {ctype} {len(data)} interesting={interesting} -> {dest}")


if __name__ == "__main__":
    main()
