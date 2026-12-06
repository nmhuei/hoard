#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import hashlib
import json
import sys

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "captcha_images"
OUT.mkdir(exist_ok=True)


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    s = requests.Session()
    form = s.get(urljoin(BASE, "form4.php"), timeout=15)
    img = s.get(urljoin(BASE, "captcha/captchabroken4.php?new"), timeout=15)
    suffix = "png" if "png" in img.headers.get("content-type", "") else "bin"
    path = OUT / f"captcha4_{nonce}.{suffix}"
    path.write_bytes(img.content)
    print(json.dumps({
        "nonce": nonce,
        "form_status": form.status_code,
        "image_status": img.status_code,
        "image_path": str(path),
        "content_type": img.headers.get("content-type"),
        "bytes": len(img.content),
        "sha256": hashlib.sha256(img.content).hexdigest(),
        "cookies": s.cookies.get_dict(),
        "headers": dict(img.headers),
        "first32_hex": img.content[:32].hex(),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
