#!/usr/bin/env python3
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE = "http://chal2.teagod.tech:3000/"
OUT = Path(__file__).with_suffix("").parent / "review_pages"
OUT.mkdir(exist_ok=True)


def save(name, resp):
    p = OUT / f"{name}.html"
    p.write_text(resp.text, encoding="utf-8", errors="replace")
    print(f"\n=== {name} {resp.status_code} {resp.url} ===")
    print(f"location={resp.headers.get('location')} set-cookie={resp.headers.get('set-cookie')}")
    print(resp.text[:2200].replace("\n", "\\n"))
    for flag in re.findall(r"NHNC\{[^}]+\}", resp.text):
        print(f"FLAG {flag}")


def main():
    if len(sys.argv) != 4:
        print("usage: continue_review.py <username> <password> <book_id>")
        raise SystemExit(2)
    user, pw, bid = sys.argv[1:]
    s = requests.Session()
    save("login", s.post(urljoin(BASE, "/login"), data={"username": user, "password": pw}, timeout=10, allow_redirects=True))
    save("submit_review", s.post(urljoin(BASE, f"/books/{bid}/submit-review"), timeout=10, allow_redirects=True))
    for i in range(40):
        detail = s.get(urljoin(BASE, f"/books/{bid}"), timeout=10)
        save(f"detail_{i}", detail)
        ar = s.get(urljoin(BASE, f"/api/books/{bid}/comments"), timeout=10)
        print(f"API_COMMENTS {i} {ar.status_code} {ar.text[:2000]}")
        all_text = detail.text + "\n" + ar.text
        flags = re.findall(r"NHNC\{[^}]+\}", all_text)
        if flags:
            print("FOUND_FLAGS " + " ".join(flags))
            return
        if "reviewed" in detail.text.lower() and "pending" not in detail.text.lower():
            print("REVIEWED_NO_FLAG")
        time.sleep(3)


if __name__ == "__main__":
    main()
