#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import json
import re
import sys
import time

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "counter_probe"
OUT.mkdir(exist_ok=True)


def extract_count(text):
    m = re.search(r"You need\s+([0-9]+)", text)
    return int(m.group(1)) if m else None


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    s = requests.Session()
    s.get(urljoin(BASE, "form4.php"), timeout=15)
    results = []
    for i in range(3):
        answer = f"probe-{nonce}-{i}"
        r = s.post(urljoin(BASE, "captcha4.php"), data={"captcha": answer}, timeout=15)
        (OUT / f"post_{i}.html").write_text(r.text, encoding="utf-8", errors="replace")
        results.append({
            "i": i,
            "answer": answer,
            "status": r.status_code,
            "need": extract_count(r.text),
            "flag_like": re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", r.text),
            "excerpt": " ".join(re.sub(r"<[^>]+>", " ", r.text).split())[:300],
        })
        time.sleep(0.2)
    print(json.dumps({"nonce": nonce, "cookies": s.cookies.get_dict(), "results": results}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
