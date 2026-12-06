#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import json
import re
import sys

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "post_tests"
OUT.mkdir(exist_ok=True)


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    answer = sys.argv[2] if len(sys.argv) > 2 else f"wrong-{nonce}"
    s = requests.Session()
    form = s.get(urljoin(BASE, "form4.php"), timeout=15)
    resp = s.post(urljoin(BASE, "captcha4.php"), data={"captcha": answer}, timeout=15)
    (OUT / "form4_before.html").write_text(form.text, encoding="utf-8", errors="replace")
    (OUT / "captcha4_post.html").write_text(resp.text, encoding="utf-8", errors="replace")
    flags = re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", resp.text)
    summary = {
        "nonce": nonce,
        "answer": answer,
        "form_status": form.status_code,
        "post_status": resp.status_code,
        "post_url": resp.url,
        "cookies": s.cookies.get_dict(),
        "flag_like": flags,
        "contains_nonce": nonce in resp.text,
        "title_match": re.findall(r"<title>(.*?)</title>", resp.text, flags=re.I | re.S),
        "text_excerpt": " ".join(re.sub(r"<[^>]+>", " ", resp.text).split())[:1000],
    }
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
