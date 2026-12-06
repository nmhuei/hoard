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


def open_req(opener, url, data=None, name="response.bin", referer=None):
    headers = {"User-Agent": "captcha-i-browser-faithful/1.0", "Accept": "*/*"}
    if referer:
        headers["Referer"] = referer
    body = None
    if data is not None:
        body = urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    resp = opener.open(Request(url, data=body, headers=headers), timeout=15)
    raw = resp.read()
    (OUT / name).write_bytes(raw)
    print(f"{'POST' if data else 'GET'} {url} -> {resp.status} {resp.geturl()} len={len(raw)} saved={name}")
    print("headers:", dict(resp.headers))
    return raw.decode("utf-8", "replace"), raw


def main():
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    form_text, _ = open_req(opener, FORM, name="faithful_form1.html")
    token_m = re.search(r'if \(A == "([^"]+)"\)', form_text)
    img_m = re.search(r'<img[^>]+src="([^"]+)"', form_text, re.I)
    if not token_m or not img_m:
        print("missing token or image", file=sys.stderr)
        return 2
    token = token_m.group(1)
    img_url = urljoin(FORM, img_m.group(1))
    print(f"token={token} img={img_url} cookies={[(c.name, c.value) for c in jar]}")
    _, img_raw = open_req(opener, img_url, name="faithful_captcha.jpg", referer=FORM)
    print(f"image_magic={img_raw[:12]!r} cookies={[(c.name, c.value) for c in jar]}")
    post_text, post_raw = open_req(opener, SUBMIT, data={"captcha": token}, name="faithful_post.html", referer=FORM)
    print("--- post text ---")
    print(post_text)
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}./+=:-]+", post_text)))
    print("FLAGS:", " ".join(flags) if flags else "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
