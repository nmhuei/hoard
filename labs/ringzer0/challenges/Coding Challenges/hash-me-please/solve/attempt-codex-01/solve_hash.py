#!/usr/bin/env python3
import hashlib
import html
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10013/"
ALT_BASE = "http://challenges.ringzer0team.com:10013/"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ringzer0-solver/1.0"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        return resp.geturl(), resp.read().decode("utf-8", errors="replace")


def extract_message(body):
    match = re.search(
        r"----- BEGIN MESSAGE -----<br />\s*(.*?)<br />\s*----- END MESSAGE -----",
        body,
        re.S,
    )
    if not match:
        raise ValueError("message markers not found")
    text = html.unescape(match.group(1))
    text = re.sub(r"<[^>]+>", "", text)
    return text.strip()


def find_flag(body):
    match = re.search(r"FLAG-[A-Za-z0-9_{}:;,.@!#$%^&*()+/=\[\]\-]+", body)
    return match.group(0) if match else None


def submit(base_url, digest):
    url = base_url + "?" + urllib.parse.urlencode({"r": digest})
    _, body = fetch(url)
    return body


def main():
    start = time.time()
    _, body = fetch(BASE)
    msg = extract_message(body)
    variants = [
        ("stripped", msg),
        ("raw-plus-newline", msg + "\n"),
        ("raw-crlf", msg + "\r\n"),
    ]
    print(f"message_len={len(msg)}")
    last = ""
    for label, candidate in variants:
        digest = hashlib.sha512(candidate.encode()).hexdigest()
        elapsed = time.time() - start
        print(f"trying={label} elapsed={elapsed:.3f} digest={digest}")
        for base in (BASE, ALT_BASE):
            try:
                body = submit(base, digest)
            except Exception as exc:
                print(f"submit_error base={base} {type(exc).__name__}: {exc}")
                continue
            flag = find_flag(body)
            print(f"submit_base={base} response_len={len(body)} flag={flag or ''}")
            if flag:
                print(f"FLAG {flag}")
                return 0
            last = body
    print("NO_FLAG")
    print(last[:1000])
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
