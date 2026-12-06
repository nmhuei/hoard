#!/usr/bin/env python3
import hashlib
import os
import re
import urllib.error
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "probe_sources")
MD5 = "2e76cce22d72041586086baa6ef09e66"
CHAL = "332"

URLS = [
    f"https://ringzer0ctf.com/challenges/{CHAL}",
    f"https://ringzer0ctf.com/challenges/{CHAL}/download",
    f"https://ringzer0ctf.com/challenges/{CHAL}/download/{MD5}",
    f"https://ringzer0ctf.com/challenges/download/{CHAL}",
    f"https://ringzer0ctf.com/challenges/download/{MD5}",
    f"https://ringzer0ctf.com/download/{MD5}",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
    f"https://ringzer0ctf.com/files/{MD5}",
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    "https://www.radionugget.com/en/blog/onandoff",
]


def safe_name(url):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_")[:160]


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 ctf-intake-probe/1.0",
            "Referer": f"https://ringzer0ctf.com/challenges/{CHAL}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read()
            headers = str(r.headers)
            final = r.geturl()
            status = r.status
    except urllib.error.HTTPError as e:
        body = e.read()
        headers = str(e.headers)
        final = e.geturl()
        status = e.code
    except Exception as e:
        return {"url": url, "error": repr(e)}
    name = safe_name(url)
    body_path = os.path.join(OUT, name + ".body")
    head_path = os.path.join(OUT, name + ".headers")
    with open(body_path, "wb") as f:
        f.write(body)
    with open(head_path, "w", encoding="utf-8", errors="replace") as f:
        f.write(f"URL: {url}\nFINAL: {final}\nSTATUS: {status}\n")
        f.write(headers)
    return {
        "url": url,
        "final": final,
        "status": status,
        "len": len(body),
        "md5": hashlib.md5(body).hexdigest(),
        "zip": body.startswith(b"PK\x03\x04"),
        "body": body_path,
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in URLS:
        print(fetch(url))


if __name__ == "__main__":
    main()
