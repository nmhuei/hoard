#!/usr/bin/env python3
import hashlib
import os
import re
import urllib.request

MD5 = "6a265b9d1dedbdd4a4afb25aff74ad71"
CID = "334"
OUT = os.path.join(os.path.dirname(__file__), "route_probe")
URLS = [
    f"https://ringzer0ctf.com/challenges/{CID}",
    f"https://ringzer0ctf.com/challenges/{CID}/",
    f"https://ringzer0ctf.com/challenges/{CID}/download",
    f"https://ringzer0ctf.com/challenges/download/{CID}",
    f"https://ringzer0ctf.com/challenges/download/{MD5}",
    f"https://ringzer0ctf.com/challenges/files/{MD5}",
    f"https://ringzer0ctf.com/challenges/files/{MD5}.zip",
    f"https://ringzer0ctf.com/files/{MD5}",
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
]


def safe_name(url):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_")[:180]


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in URLS:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = resp.read()
                final = resp.geturl()
                ctype = resp.headers.get_content_type()
                status = resp.status
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        digest = hashlib.md5(data).hexdigest()
        dest = os.path.join(OUT, safe_name(url) + ".body")
        with open(dest, "wb") as f:
            f.write(data)
        magic = data[:8]
        print(f"GET {status} {url} -> {final} {ctype} {len(data)} md5={digest} magic={magic!r} file={dest}")


if __name__ == "__main__":
    main()
