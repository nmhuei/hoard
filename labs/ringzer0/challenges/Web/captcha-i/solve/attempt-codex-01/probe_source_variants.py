#!/usr/bin/env python3
import sys
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BASE = "http://challenges.ringzer0ctf.com:10138/"
OUT = Path(__file__).resolve().parent
PATHS = [
    "form1.phps",
    "captcha1.phps",
    "form1.php~",
    "captcha1.php~",
    "form1.php.bak",
    "captcha1.php.bak",
    "form1.php.txt",
    "captcha1.php.txt",
    "captcha/captchabroken.phps",
    "captcha/captchabroken.php~",
]


def main():
    for path in PATHS:
        url = urljoin(BASE, path)
        try:
            with urlopen(Request(url, headers={"User-Agent": "captcha-i-source-probe/1.0"}), timeout=10) as resp:
                raw = resp.read()
                status = resp.status
                ctype = resp.headers.get("Content-Type", "")
        except Exception as e:
            print(f"{path}: {type(e).__name__}: {e}")
            continue
        name = "source_" + path.replace("/", "_")
        (OUT / name).write_bytes(raw)
        preview = raw[:300].decode("utf-8", "replace").replace("\n", "\\n")
        print(f"{path}: status={status} ctype={ctype} len={len(raw)} saved={name} preview={preview}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
