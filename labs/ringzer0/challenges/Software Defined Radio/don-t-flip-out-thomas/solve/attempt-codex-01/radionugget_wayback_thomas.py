#!/usr/bin/env python3
import json
import os
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "radionugget_wayback")
TARGETS = [
    "https://www.radionugget.com/en/blog/thomas",
    "https://radionugget.com/en/blog/thomas",
    "https://www.radionugget.com/images/blog/2024/thomas/thomas7.webp",
    "https://www.radionugget.com/images/blog/2024/thomas/thomas4.webp",
    "https://www.radionugget.com/images/blog/2024/thomas/thomas5.webp",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-wayback-thomas/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.geturl(), r.headers.get_content_type(), r.read()


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    for target in TARGETS:
        url = "https://web.archive.org/cdx?" + urllib.parse.urlencode({
            "url": target,
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest",
            "filter": "statuscode:200",
            "collapse": "digest",
        })
        try:
            status, final, ctype, data = fetch(url)
        except Exception as exc:
            print(f"ERR CDX {target}: {exc}")
            continue
        path = save("cdx_" + str(abs(hash(target))) + ".json", data)
        print(f"CDX {target} -> {status} {ctype} {len(data)} {path}")
        try:
            rows = json.loads(data.decode("utf-8", "replace"))
        except Exception:
            print(data[:500])
            continue
        for row in rows[1:8]:
            print("ROW", row)
        for row in rows[1:3]:
            ts, orig = row[0], row[1]
            snap = f"https://web.archive.org/web/{ts}if_/{orig}"
            try:
                s, f, ct, body = fetch(snap)
            except Exception as exc:
                print(f"ERR SNAP {snap}: {exc}")
                continue
            out = save(f"snap_{ts}_{os.path.basename(urllib.parse.urlparse(orig).path) or 'page'}", body)
            print(f"SNAP {snap} -> {s} {ct} {len(body)} magic={body[:8]!r} {out}")


if __name__ == "__main__":
    main()
