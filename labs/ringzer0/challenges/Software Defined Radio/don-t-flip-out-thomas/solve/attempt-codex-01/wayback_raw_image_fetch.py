#!/usr/bin/env python3
import hashlib
import os
import urllib.request

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "wayback_raw_images")
TIMESTAMPS = ["20250914114849", "20260217235057"]
IMAGES = ["thomas4.webp", "thomas5.webp", "thomas7.webp"]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-wayback-raw-image/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.geturl(), r.headers.get_content_type(), r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for ts in TIMESTAMPS:
        for image in IMAGES:
            orig = f"https://www.radionugget.com/images/blog/2024/thomas/{image}"
            for mode in ["im_", "if_"]:
                url = f"https://web.archive.org/web/{ts}{mode}/{orig}"
                try:
                    status, final, ctype, data = fetch(url)
                except Exception as exc:
                    print(f"ERR {ts} {mode} {image}: {exc}")
                    continue
                sha = hashlib.sha256(data).hexdigest()
                dest = os.path.join(OUT, f"{ts}_{mode}_{image}")
                with open(dest, "wb") as f:
                    f.write(data)
                print(f"FETCH {ts} {mode} {image} -> {status} {ctype} {len(data)} sha256={sha} magic={data[:12]!r} file={dest} final={final}")


if __name__ == "__main__":
    main()
