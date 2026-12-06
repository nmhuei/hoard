#!/usr/bin/env python3
import os
import re
import sys
import urllib.parse
import urllib.request

BASE = "https://www.radionugget.com/en/blog/thomas"
OUT = os.path.join(os.path.dirname(__file__), "public_assets")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read(), resp.geturl(), resp.headers.get_content_type()


def main():
    os.makedirs(OUT, exist_ok=True)
    body, final_url, ctype = fetch(BASE)
    html_path = os.path.join(OUT, "article.html")
    with open(html_path, "wb") as f:
        f.write(body)
    print(f"ARTICLE {final_url} {ctype} {len(body)} bytes -> {html_path}")
    text = body.decode("utf-8", "replace")
    urls = sorted(set(re.findall(r'["\']([^"\']+\.(?:webp|png|jpg|jpeg|svg))["\']', text, re.I)))
    urls += [f"/images/blog/2024/thomas/thomas{i}.webp" for i in range(1, 9)]
    seen = set()
    for rel in urls:
        full = urllib.parse.urljoin(final_url, rel)
        if full in seen:
            continue
        seen.add(full)
        name = os.path.basename(urllib.parse.urlparse(full).path)
        if not name:
            continue
        dest = os.path.join(OUT, name)
        try:
            data, got_url, img_type = fetch(full)
        except Exception as exc:
            print(f"MISS {full}: {exc}")
            continue
        with open(dest, "wb") as f:
            f.write(data)
        print(f"ASSET {got_url} {img_type} {len(data)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
