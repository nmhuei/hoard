#!/usr/bin/env python3
import re
import secrets
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE = "http://chal2.teagod.tech:3000/"
OUT = Path(__file__).with_suffix("").parent / "pages"
OUT.mkdir(exist_ok=True)


def dump(name, resp):
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "page"
    (OUT / f"{safe}.html").write_text(resp.text, encoding="utf-8", errors="replace")
    print(f"\n=== {name} {resp.status_code} {resp.url} ===")
    print(f"headers: content-type={resp.headers.get('content-type')} location={resp.headers.get('location')} set-cookie={resp.headers.get('set-cookie')}")
    print(resp.text[:1200].replace("\n", "\\n"))
    forms = re.findall(r"(<form.*?</form>)", resp.text, re.I | re.S)
    for i, form in enumerate(forms):
        print(f"--- form {i} ---")
        print(re.sub(r"\s+", " ", form)[:1600])
    for m in re.finditer(r"""(?:href|src|action)=["']([^"']+)""", resp.text, re.I):
        print(f"link/action: {m.group(1)} -> {urljoin(resp.url, m.group(1))}")


def main():
    s = requests.Session()
    for path in ["/", "/books", "/books/lemontea", "/login", "/register", "/static/app.js", "/static/style.css"]:
        dump(path, s.get(urljoin(BASE, path), timeout=10))

    user = "codex_" + secrets.token_hex(5)
    password = "Pw!" + secrets.token_hex(8)
    print(f"\nACCOUNT {user} {password}")
    # Try common field names after printing forms.
    candidates = [
        {"username": user, "password": password},
        {"name": user, "password": password},
        {"user": user, "password": password},
    ]
    reg = None
    for data in candidates:
        r = s.post(urljoin(BASE, "/register"), data=data, timeout=10, allow_redirects=True)
        print(f"register_try fields={list(data)} status={r.status_code} final={r.url}")
        if "logout" in r.text.lower() or "/submit" in r.text or "login" not in r.url:
            reg = r
            break
    if reg is None:
        reg = r
    dump("after_register", reg)
    dump("submit_get", s.get(urljoin(BASE, "/submit"), timeout=10))
    dump("me_or_dashboard", s.get(urljoin(BASE, "/me"), timeout=10))
    dump("my_books", s.get(urljoin(BASE, "/my"), timeout=10))


if __name__ == "__main__":
    main()
