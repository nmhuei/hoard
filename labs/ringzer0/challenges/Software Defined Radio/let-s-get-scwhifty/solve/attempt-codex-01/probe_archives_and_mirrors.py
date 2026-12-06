#!/usr/bin/env python3
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "archive_probe")
os.makedirs(OUT, exist_ok=True)
UA = "ctf-solving-intake/1.0"

TARGETS = [
    "https://www.radionugget.com/en/blog/scwhifty",
    "https://www.radionugget.com/images/blog/2024/scwhifty/scwhifty7.webp",
    "https://www.radionugget.com/images/blog/2024/scwhifty/scwhifty6.webp",
    "https://ringzer0ctf.com/challenges/wu/333/?doc=12721",
]
QUERIES = [
    '"SDR-333-Let\\\'s Get Scwhifty.pdf"',
    '"SDR-333-Let" "Scwhifty.pdf"',
    '"sdr-challenge2.cfile"',
    '"1d3e3cfb8db99defb7be1aa1169bec2c"',
    '"The aliens are on to us" "tin foil hats"',
]


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(name, data):
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", name)[:180]
    path = os.path.join(OUT, safe)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    for target in TARGETS:
        cdx = "https://web.archive.org/cdx?url=" + urllib.parse.quote(target, safe="") + "&output=json&fl=timestamp,original,statuscode,mimetype,digest&filter=statuscode:200&collapse=digest"
        try:
            final, ct, data = fetch(cdx)
        except Exception as e:
            print("CDX_FAIL", target, e)
            continue
        print("CDX", target, data[:1000].decode("utf-8", "replace"))
        try:
            rows = json.loads(data)
        except Exception:
            continue
        for row in rows[1:4]:
            ts = row[0]
            raw = f"https://web.archive.org/web/{ts}id_/{target}"
            try:
                got, rct, body = fetch(raw, timeout=45)
            except Exception as e:
                print("ARCHIVE_FETCH_FAIL", raw, e)
                continue
            path = save(f"{ts}_{urllib.parse.urlparse(target).path}", body)
            print("ARCHIVE", raw, "->", got, rct, len(body), body[:8], path)
            txt = body[:200000].decode("utf-8", "replace")
            for m in re.finditer(r".{0,100}(?:FLAG-|sdr-challenge2|Scwhifty|1d3e3cfb).{0,140}", txt, re.I | re.S):
                print("SNIP", re.sub(r"\s+", " ", m.group(0))[:260])

    for q in QUERIES:
        url = "https://r.jina.ai/http://r.jina.ai/http://www.bing.com/search?q=" + urllib.parse.quote(q)
        try:
            final, ct, data = fetch(url, timeout=45)
        except Exception as e:
            print("SEARCH_FAIL", q, e)
            continue
        txt = data.decode("utf-8", "replace")
        print("SEARCH", q, final, ct, len(data))
        for line in txt.splitlines()[:120]:
            if any(k.lower() in line.lower() for k in ["scwhifty", "sdr-333", "sdr-challenge2", "1d3e3cfb", "flag-"]):
                print("  ", line[:300])


if __name__ == "__main__":
    main()
