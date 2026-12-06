#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import html
import re
import sys
import urllib.parse
import urllib.request


BASE_URL = "http://challenges.ringzer0ctf.com:10014/"
FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9_-]+")
MESSAGE_RE = re.compile(
    r"----- BEGIN MESSAGE -----<br />\s*([01\s]+?)<br />\s*----- END MESSAGE -----",
    re.S,
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-solver"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.read().decode("utf-8", errors="replace")


def binary_ascii_to_bytes(bits: str) -> bytes:
    compact = re.sub(r"\s+", "", bits)
    if len(compact) % 8:
        raise ValueError(f"binary length {len(compact)} is not byte-aligned")
    return bytes(int(compact[i : i + 8], 2) for i in range(0, len(compact), 8))


def solve_once() -> tuple[str, str, str]:
    page = fetch(BASE_URL)
    match = MESSAGE_RE.search(page)
    if not match:
        raise RuntimeError("message block not found")
    message = binary_ascii_to_bytes(match.group(1))
    digest = hashlib.sha512(message).hexdigest()
    submit_url = BASE_URL + "?" + urllib.parse.urlencode({"r": digest})
    response = fetch(submit_url)
    flag_match = FLAG_RE.search(response)
    if not flag_match:
        raise RuntimeError("flag not found in submission response")
    return html.unescape(flag_match.group(0)), digest, message.decode("ascii", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default="", help="echo marker for reproducibility checks")
    args = parser.parse_args()
    try:
        flag, digest, message = solve_once()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.nonce:
        print(f"NONCE:{args.nonce}")
    print(f"message_len:{len(message)}")
    print(f"sha512:{digest}")
    print(f"flag:{flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
