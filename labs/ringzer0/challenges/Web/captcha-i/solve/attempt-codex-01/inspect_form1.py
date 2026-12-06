#!/usr/bin/env python3
import re
import sys
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10138/"
FORM = urljoin(BASE, "form1.php")
OUT = Path(__file__).resolve().parent


def fetch(opener, url, name):
    req = Request(url, headers={"User-Agent": "captcha-i-form-inspect/1.0"})
    r = opener.open(req, timeout=15)
    data = r.read()
    path = OUT / name
    path.write_bytes(data)
    print(f"GET {url} -> {r.status} {r.geturl()} len={len(data)} saved={path.name}")
    print("headers:", dict(r.headers))
    return data.decode("utf-8", "replace")


def main():
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    text = fetch(opener, FORM, "form1.html")
    print("cookies:", [(c.name, c.value, c.path) for c in jar])
    print("\n--- full body ---")
    print(text)
    print("\n--- refs ---")
    refs = []
    for m in re.finditer(r"""(?:src|href|action)=["']([^"']+)""", text, re.I):
        u = urljoin(FORM, m.group(1))
        refs.append(u)
        print(m.group(0), "=>", u)
    for i, tag in enumerate(re.findall(r"<form\b.*?</form>", text, flags=re.I | re.S), 1):
        print(f"\nFORM {i}:\n{tag}")
    for i, u in enumerate(refs, 1):
        if any(ext in u.lower() for ext in [".png", ".jpg", ".jpeg", ".gif", ".php"]):
            try:
                fetch(opener, u, f"ref_{i}_{Path(u.split('?')[0]).name or 'index'}")
            except Exception as e:
                print(f"ref fetch failed {u}: {e}")


if __name__ == "__main__":
    sys.exit(main())
