#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
UA = "captcha-i-writeup-surface-probe/1.0"

URLS = [
    "https://ringzer0ctf.com/challenges/wu/138",
    "https://ringzer0ctf.com/challenges/wu/138/",
    "https://ringzer0ctf.com/challenges/138/writeup",
    "https://ringzer0ctf.com/challenges/138/writeups",
    "https://ringzer0ctf.com/challenges/writeup/138",
    "https://ringzer0ctf.com/challenges/writeups/138",
    "https://ringzer0ctf.com/api/challenges/138/writeups",
]

CDX_QUERIES = [
    "https://web.archive.org/cdx?"
    + urlencode(
        {
            "url": "ringzer0ctf.com/challenges/wu/138*",
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest",
            "filter": "statuscode:200",
            "collapse": "digest",
        }
    ),
    "https://web.archive.org/cdx?"
    + urlencode(
        {
            "url": "ringzer0ctf.com/challenges/138*",
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest",
            "filter": "statuscode:200",
            "collapse": "digest",
        }
    ),
]


def fetch(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json,*/*"})
    try:
        with urlopen(req, timeout=20) as resp:
            return resp.status, resp.geturl(), dict(resp.headers), resp.read()
    except HTTPError as e:
        return e.code, e.geturl(), dict(e.headers), e.read()
    except URLError as e:
        return 0, url, {}, str(e).encode()


def summarize(label, status, final_url, headers, raw):
    text = raw.decode("utf-8", "replace")
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}./+=:-]+", text)))
    markers = []
    for needle in ["Captcha I", "captchabroken", "10138", "login", "FLAG-"]:
        if needle.lower() in text.lower():
            markers.append(needle)
    print(f"\n== {label} ==")
    print(f"status={status} final={final_url} len={len(raw)} ctype={headers.get('Content-Type','')}")
    print(f"markers={markers} flags={flags}")
    print(text[:700].replace("\n", "\\n"))
    return flags


def main():
    all_flags = set()
    for i, url in enumerate(URLS, 1):
        status, final_url, headers, raw = fetch(url)
        (OUT / f"writeup_surface_{i}.body").write_bytes(raw)
        all_flags.update(summarize(f"surface {i} {url}", status, final_url, headers, raw))

    archived_urls = []
    for i, url in enumerate(CDX_QUERIES, 1):
        status, final_url, headers, raw = fetch(url)
        (OUT / f"archive_cdx_{i}.json").write_bytes(raw)
        summarize(f"cdx {i}", status, final_url, headers, raw)
        try:
            rows = json.loads(raw.decode("utf-8", "replace"))
            for row in rows[1:]:
                if len(row) >= 2:
                    archived_urls.append((row[0], row[1]))
        except Exception:
            pass

    for j, (ts, original) in enumerate(archived_urls[:10], 1):
        archive_url = f"https://web.archive.org/web/{quote(ts, safe='')}/{original}"
        status, final_url, headers, raw = fetch(archive_url)
        (OUT / f"archive_page_{j}.body").write_bytes(raw)
        all_flags.update(summarize(f"archive page {j} {archive_url}", status, final_url, headers, raw))

    print("\nALL_FLAGS:", " ".join(sorted(all_flags)) if all_flags else "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
