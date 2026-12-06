#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

OUT = Path(__file__).resolve().parent
UA = "captcha-i-commoncrawl-exact/1.0"
INDEXES = [
    "CC-MAIN-2026-23",
    "CC-MAIN-2026-18",
    "CC-MAIN-2025-51",
    "CC-MAIN-2024-51",
]
URL_PATTERNS = [
    "challenges.ringzer0ctf.com:10138/*",
    "ringzer0ctf.com/challenges/138*",
    "ringzer0ctf.com/challenges/wu/138*",
]


def fetch(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/plain,*/*"})
    try:
        with urlopen(req, timeout=30) as resp:
            return resp.status, resp.geturl(), dict(resp.headers), resp.read()
    except HTTPError as e:
        return e.code, e.geturl(), dict(e.headers), e.read()
    except URLError as e:
        return 0, url, {}, str(e).encode()


def main():
    captures = []
    for idx in INDEXES:
        for pat in URL_PATTERNS:
            url = f"https://index.commoncrawl.org/{idx}-index?" + urlencode({"url": pat, "output": "json"})
            status, final, headers, raw = fetch(url)
            safe = re.sub(r"[^A-Za-z0-9]+", "_", idx + "_" + pat)
            (OUT / f"cc_{safe}.jsonl").write_bytes(raw)
            lines = [ln for ln in raw.decode("utf-8", "replace").splitlines() if ln.strip()]
            print(f"{idx} {pat}: status={status} lines={len(lines)}")
            for ln in lines[:20]:
                try:
                    row = json.loads(ln)
                except Exception:
                    print("  ", ln[:300])
                    continue
                if not isinstance(row, dict):
                    print("  ", repr(row)[:300])
                    continue
                print("  ", row.get("timestamp"), row.get("status"), row.get("mime"), row.get("url"))
                if row.get("status") == "200":
                    captures.append(row)
    print(f"captures_200={len(captures)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
