#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import json
import re
import sys
import time

import requests

from solve_captcha4 import decode_secret, jpeg_comments


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "run_1000"
OUT.mkdir(exist_ok=True)
PROGRESS = OUT / "progress.jsonl"
FINAL = OUT / "final.html"


def parse_success(text):
    m = re.search(r"You now have\s+([0-9]+)\s+success", text)
    return int(m.group(1)) if m else None


def parse_need(text):
    m = re.search(r"You need\s+([0-9]+)", text)
    return int(m.group(1)) if m else None


def flags(text):
    return re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", text)


def one_round(s):
    img = s.get(urljoin(BASE, "captcha/captchabroken4.php?new"), timeout=15)
    secrets = [c.split(":", 1)[1].strip() for c in jpeg_comments(img.content) if c.startswith("SECRET:")]
    if not secrets:
        raise RuntimeError("no SECRET comment in captcha image")
    answer = decode_secret(secrets[0])
    resp = s.post(urljoin(BASE, "captcha4.php"), data={"captcha": answer}, timeout=15)
    return secrets[0], answer, resp


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    target = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    delay = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
    max_attempts = int(sys.argv[4]) if len(sys.argv) > 4 else target + 10
    s = requests.Session()
    form = s.get(urljoin(BASE, "form4.php"), timeout=15)
    if form.status_code != 200:
        raise RuntimeError(f"form status {form.status_code}")

    last_success = 0
    last_excerpt = ""
    for attempt in range(1, max_attempts + 1):
        secret, answer, resp = one_round(s)
        text = resp.text
        f = flags(text)
        success = parse_success(text)
        need = parse_need(text)
        last_success = success or last_success
        last_excerpt = " ".join(re.sub(r"<[^>]+>", " ", text).split())[:700]
        row = {
            "nonce": nonce,
            "attempt": attempt,
            "cookies": s.cookies.get_dict(),
            "success": success,
            "need": need,
            "secret_kind": secret.split(",", 1)[0],
            "answer": answer,
            "flag_like": f,
            "status": resp.status_code,
        }
        with PROGRESS.open("a", encoding="utf-8") as fp:
            fp.write(json.dumps(row, sort_keys=True) + "\n")
        if attempt == 1 or attempt % 25 == 0 or f:
            print(json.dumps({**row, "excerpt": last_excerpt}, sort_keys=True), flush=True)
        if f:
            FINAL.write_text(text, encoding="utf-8", errors="replace")
            print(json.dumps({"nonce": nonce, "done": True, "attempt": attempt, "success": success, "flag_like": f, "excerpt": last_excerpt}, indent=2, sort_keys=True), flush=True)
            return
        time.sleep(delay)
    FINAL.write_text(last_excerpt, encoding="utf-8", errors="replace")
    raise SystemExit(f"flag not reached; last_success={last_success}")


if __name__ == "__main__":
    main()
