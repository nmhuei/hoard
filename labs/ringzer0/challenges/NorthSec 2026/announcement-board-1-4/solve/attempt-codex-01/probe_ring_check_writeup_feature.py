#!/usr/bin/env python3
import re
import urllib.parse
import urllib.request

RAW = "https://raw.githubusercontent.com/RingZer0CTF/ringzer0CTF/master/ring_check-r0/ring_check-r0.py"


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def main() -> None:
    src = fetch(RAW)
    print("=== writeup-related source lines")
    for i, line in enumerate(src.splitlines(), 1):
        if re.search(r"write|wu|write-up|writeup|api|challenge", line, re.I):
            print(f"{i}: {line[:220]}")

    candidates = sorted(set(re.findall(r"https?://[^'\" ]+|/api/[A-Za-z0-9_/?=&.-]+|/[A-Za-z0-9_/?=&.-]*write[A-Za-z0-9_/?=&.-]*", src)))
    print("=== endpoint candidates")
    for c in candidates:
        print(c)

    # Probe only documented/public-looking GET endpoints. No login, no credentials.
    probes = [
        "https://ringzer0ctf.com/api/writeups/420",
        "https://ringzer0ctf.com/api/challenge/420/writeups",
        "https://ringzer0ctf.com/api/challenges/420/writeups",
        "https://ringzer0ctf.com/writeup/users/420",
        "https://ringzer0ctf.com/challenges/writeups/420",
    ]
    print("=== public endpoint probes")
    for url in probes:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon"})
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read(800).decode("utf-8", "replace")
                print(url, r.status, r.geturl(), body.replace("\n", " ")[:500])
        except Exception as exc:
            print(url, "ERR", repr(exc))


if __name__ == "__main__":
    main()
