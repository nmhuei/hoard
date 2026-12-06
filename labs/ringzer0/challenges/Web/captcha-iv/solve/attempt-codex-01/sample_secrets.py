#!/usr/bin/env python3
from urllib.parse import urljoin
import json
import sys

import requests

from solve_captcha4 import decode_secret, jpeg_comments


BASE = "http://challenges.ringzer0ctf.com:10324/"


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    s = requests.Session()
    s.get(urljoin(BASE, "form4.php"), timeout=15)
    samples = []
    for _ in range(n):
        img = s.get(urljoin(BASE, "captcha/captchabroken4.php?new"), timeout=15)
        secrets = [c.split(":", 1)[1].strip() for c in jpeg_comments(img.content) if c.startswith("SECRET:")]
        secret = secrets[0] if secrets else ""
        try:
            answer = decode_secret(secret)
            ok = True
        except Exception as e:
            answer = repr(e)
            ok = False
        samples.append({"secret": secret, "kind": secret.split(",", 1)[0] if "," in secret else "", "ok": ok, "answer": answer})
    print(json.dumps(samples, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
