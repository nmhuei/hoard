#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parent
OUT = BASE / "ringzer0_public_surfaces"
OUT.mkdir(exist_ok=True)

URLS = [
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/challenges/297",
    "https://ringzer0ctf.com/api/challenge/297",
    "https://ringzer0ctf.com/api/writeups",
    "https://ringzer0ctf.com/api/writeups/297",
    "https://ringzer0ctf.com/api/writeup/297",
    "https://ringzer0ctf.com/challenges/297",
    "https://ringzer0ctf.com/writeups",
    "https://ringzer0ctf.com/writeups/297",
    "https://ringzer0ctf.com/writeup/297",
    "https://ringzer0ctf.com/challenges/297/writeups",
]


def fetch(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"})
    try:
        with urlopen(req, timeout=20) as r:
            data = r.read()
            return r.status, dict(r.headers), data
    except HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except URLError as e:
        return "ERR", {}, repr(e).encode()


def save_name(url):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", url).strip("_")[:180]


def main():
    for url in URLS:
        status, headers, data = fetch(url)
        name = save_name(url)
        (OUT / f"{name}.body").write_bytes(data)
        (OUT / f"{name}.headers.json").write_text(json.dumps(headers, indent=2, sort_keys=True))
        text = data.decode("utf-8", "replace")
        hits = []
        for pat in [
            r"FLAG-[A-Za-z0-9]+",
            r"(?i).{0,80}(?:hacking skill|optional|APT group|Breached Company|297|writeup|solution|itgovernance).{0,160}",
            r"https?://[^\"'<>\\s]+",
        ]:
            for m in re.finditer(pat, text):
                s = m.group(0).strip()
                if s not in hits:
                    hits.append(s)
        row = {
            "url": url,
            "status": status,
            "bytes": len(data),
            "location": headers.get("Location") or headers.get("location"),
            "hits": hits[:20],
        }
        print(json.dumps(row, ensure_ascii=False))

    for body in OUT.glob("*api_challenges.body"):
        txt = body.read_text(errors="replace")
        for m in re.finditer(r".{0,600}(?:\"id\"\\s*:\\s*297|\"297\"|hacking skill).{0,900}", txt, re.I | re.S):
            print("API_RECORD", re.sub(r"\\s+", " ", m.group(0))[:1600])
    return 0


if __name__ == "__main__":
    sys.exit(main())
