#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import hashlib
import json
import re
import sys
import base64
import codecs

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "solve_runs"
OUT.mkdir(exist_ok=True)


def jpeg_comments(data):
    comments = []
    if not data.startswith(b"\xff\xd8"):
        return comments
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xD9, 0xDA):
            break
        if i + 2 > len(data):
            break
        length = int.from_bytes(data[i:i + 2], "big")
        segment = data[i + 2:i + length]
        if marker == 0xFE:
            comments.append(segment.decode("latin-1", errors="replace"))
        i += length
    return comments


def decode_secret(secret):
    secret = secret.strip()
    kind, value = secret.split(",", 1)
    if kind == "HEX":
        return bytes.fromhex(value).decode("ascii")
    if kind == "BASE64":
        return base64.b64decode(value).decode("ascii")
    if kind == "ROT13":
        return codecs.decode(value, "rot_13")
    raise ValueError(f"unsupported secret kind: {kind}")


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    s = requests.Session()
    form = s.get(urljoin(BASE, "form4.php"), timeout=15)
    img = s.get(urljoin(BASE, "captcha/captchabroken4.php?new"), timeout=15)
    comments = jpeg_comments(img.content)
    secrets = [c.split(":", 1)[1].strip() for c in comments if c.startswith("SECRET:")]
    if not secrets:
        raise SystemExit("no SECRET comment in captcha image")
    answer = decode_secret(secrets[0])
    post = s.post(urljoin(BASE, "captcha4.php"), data={"captcha": answer}, timeout=15)

    run_id = nonce.replace("/", "_")
    (OUT / f"{run_id}_form.html").write_text(form.text, encoding="utf-8", errors="replace")
    (OUT / f"{run_id}_captcha.jpg").write_bytes(img.content)
    (OUT / f"{run_id}_post.html").write_text(post.text, encoding="utf-8", errors="replace")

    flags = re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", post.text)
    result = {
        "nonce": nonce,
        "cookies": s.cookies.get_dict(),
        "image_sha256": hashlib.sha256(img.content).hexdigest(),
        "comments": comments,
        "secret": secrets[0],
        "answer": answer,
        "post_status": post.status_code,
        "flag_like": flags,
        "contains_nonce": nonce in post.text,
        "excerpt": " ".join(re.sub(r"<[^>]+>", " ", post.text).split())[:1200],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
