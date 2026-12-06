#!/usr/bin/env python3
import urllib.request

HOST = "challenges.ringzer0ctf.com"
PORT = 10032


def main():
    req = urllib.request.Request(f"http://{HOST}:{PORT}/", headers={"User-Agent": "codex-ctf"})
    with urllib.request.urlopen(req, timeout=10) as r:
        print(f"STATUS {r.status}")
        print(dict(r.headers))
        print(r.read().decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()
