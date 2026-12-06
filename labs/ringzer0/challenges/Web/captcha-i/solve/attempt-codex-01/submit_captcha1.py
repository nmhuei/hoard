#!/usr/bin/env python3
import re
import sys
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10138/"
FORM = urljoin(BASE, "form1.php")
SUBMIT = urljoin(BASE, "captcha1.php")
OUT = Path(__file__).resolve().parent


def request(opener, url, data=None, name="response.html"):
    body = None
    headers = {"User-Agent": "captcha-i-submit/1.0"}
    if data is not None:
        body = urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    r = opener.open(Request(url, data=body, headers=headers), timeout=15)
    raw = r.read()
    (OUT / name).write_bytes(raw)
    text = raw.decode("utf-8", "replace")
    print(f"{'POST' if data is not None else 'GET'} {url} -> {r.status} {r.geturl()} len={len(raw)} saved={name}")
    print("headers:", dict(r.headers))
    print("\n--- body ---")
    print(text)
    flags = re.findall(r"FLAG-[^<\\s]+", text)
    if flags:
        print("\nFLAGS:", " ".join(flags))
    return text


def main():
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    form = request(opener, FORM, name="submit_get_form1.html")
    print("cookies:", [(c.name, c.value, c.path) for c in jar])
    m = re.search(r'if \(A == "([^"]+)"\)', form)
    if not m:
        print("could not extract captcha token from form JS", file=sys.stderr)
        return 2
    token = m.group(1)
    print(f"extracted captcha token: {token}")
    request(opener, SUBMIT, data={"captcha": token}, name="submit_post_captcha1.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
