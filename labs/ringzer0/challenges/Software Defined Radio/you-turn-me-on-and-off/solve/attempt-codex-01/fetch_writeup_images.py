#!/usr/bin/env python3
import os
import urllib.parse
import urllib.request

BASE = "https://www.radionugget.com"
IMAGES = [
    "/images/blog/2024/onandoff/onandoff1.webp",
    "/images/blog/2024/onandoff/onandoff2.webp",
    "/images/blog/2024/onandoff/onandoff3.svg",
    "/images/blog/2024/onandoff/onandoff4.webp",
    "/images/blog/2024/onandoff/onandoff5.webp",
    "/images/blog/2024/onandoff/onandoff6.webp",
]
OUT = os.path.join(os.path.dirname(__file__), "work", "writeup_images")


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in IMAGES:
        full = urllib.parse.urljoin(BASE, url)
        name = os.path.basename(url)
        dest = os.path.join(OUT, name)
        req = urllib.request.Request(full, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r, open(dest, "wb") as f:
            f.write(r.read())
        print(dest)


if __name__ == "__main__":
    main()
