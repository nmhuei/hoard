#!/usr/bin/env python3
import re
import sys
import time
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10138/"
FORM = urljoin(BASE, "form1.php")
SUBMIT = urljoin(BASE, "captcha1.php")
OUT = Path(__file__).resolve().parent
TOKEN_RE = re.compile(r'if \(A == "([^"]+)"\)')
IMG_RE = re.compile(r'<img[^>]+src="([^"]+)"', re.I)
COUNT_RE = re.compile(r"You now\s+(\d+)", re.I)


def open_req(opener, url, data=None, referer=None, timeout=6):
    headers = {"User-Agent": "captcha-i-sequence-diagnose/1.0", "Accept": "*/*"}
    if referer:
        headers["Referer"] = referer
    body = None
    if data is not None:
        body = urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    resp = opener.open(Request(url, data=body, headers=headers), timeout=timeout)
    raw = resp.read()
    return raw.decode("utf-8", "replace"), raw


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "image-each"
    rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    for i in range(1, rounds + 1):
        form, _ = open_req(opener, FORM)
        token = TOKEN_RE.search(form).group(1)
        img = urljoin(FORM, IMG_RE.search(form).group(1))
        if mode == "image-each" or (mode == "image-once" and i == 1):
            _, img_raw = open_req(opener, img, referer=FORM)
            print(f"round={i} image_len={len(img_raw)}")
        text, raw = open_req(opener, SUBMIT, data={"captcha": token}, referer=FORM)
        (OUT / f"diag_{mode}_{i:03d}.html").write_text(text)
        count_m = COUNT_RE.search(text)
        print(f"round={i} token={token} count={count_m.group(1) if count_m else None} len={len(raw)} snippet={text[:160]!r}")
        time.sleep(0.1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
