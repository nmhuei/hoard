#!/usr/bin/env python3
from __future__ import annotations

import urllib.request


URL = "http://challenges.ringzer0ctf.com:10014/"


def main() -> None:
    req = urllib.request.Request(URL, headers={"User-Agent": "codex-ctf-probe"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        body = resp.read().decode("utf-8", errors="replace")
        print("status:", resp.status)
        print("url:", resp.geturl())
        print("headers:")
        for key, value in resp.headers.items():
            print(f"{key}: {value}")
        print("body:")
        print(body)


if __name__ == "__main__":
    main()
