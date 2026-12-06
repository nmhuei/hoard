#!/usr/bin/env python3
import hashlib
import html
import os
import re
import sys
import urllib.parse
import urllib.request

BASE = "https://www.radionugget.com/en/blog/scwhifty"
OUT = os.path.join(os.path.dirname(__file__), "public_assets")
UA = "ctf-solving-intake/1.0"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    final, ctype, body = fetch(BASE)
    html_path = save("scwhifty.html", body)
    text = body.decode("utf-8", "replace")
    print(f"ARTICLE {final} {ctype} {len(body)} bytes -> {html_path}")
    for pat in ["FLAG-", "sdr-challenge2", "1d3e3cfb8db99defb7be1aa1169bec2c", "samples"]:
        print(f"COUNT {pat!r} = {text.lower().count(pat.lower())}")
    for m in re.finditer(r".{0,100}(?:FLAG-|sdr-challenge2|1d3e3cfb|samples/symbol|FSK|ASCII).{0,100}", text, re.I | re.S):
        snippet = re.sub(r"\s+", " ", html.unescape(m.group(0)))
        print("SNIP", snippet[:260])

    urls = sorted(set(re.findall(r'(?:"|\\")([^"\\]+(?:scwhifty|scwhifty\d|tom|rick|sdr|radio)[^"\\]*\.(?:webp|png|jpg|jpeg|svg))', text, re.I)))
    urls += sorted(set(re.findall(r'(?:"|\\")([^"\\]+\.(?:webp|png|jpg|jpeg|svg))', text, re.I)))
    seen = set()
    for raw in urls:
        raw = html.unescape(raw).replace("\\/", "/")
        url = urllib.parse.urljoin(final, raw)
        if url in seen:
            continue
        seen.add(url)
        try:
            got, ct, data = fetch(url)
        except Exception as e:
            print(f"ASSET_FAIL {url} {e}")
            continue
        parsed = urllib.parse.urlparse(got)
        name = os.path.basename(parsed.path) or hashlib.sha256(got.encode()).hexdigest()[:16]
        if "." not in name:
            ext = "bin"
            if "webp" in ct:
                ext = "webp"
            elif "png" in ct:
                ext = "png"
            elif "jpeg" in ct:
                ext = "jpg"
            elif "svg" in ct:
                ext = "svg"
            name += "." + ext
        path = save(name, data)
        print(f"ASSET {got} {ct} {len(data)} bytes -> {path}")


if __name__ == "__main__":
    main()
