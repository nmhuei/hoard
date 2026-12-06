#!/usr/bin/env python3
import socket
import subprocess
import sys

DOMAINS = [
    "ringzer0ctf.com",
    "www.ringzer0ctf.com",
    "challenges.ringzer0ctf.com",
    "mr.un1k0d3r.com",
    "un1k0d3r.com",
    "mr.un1k0d3r.net",
    "un1k0d3r.net",
]

RECORD_TYPES = ["TXT", "NS", "A", "AAAA", "MX", "CAA", "SOA"]


def run(cmd):
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, timeout=15, text=True)
    except Exception as e:
        return f"ERR {type(e).__name__}: {e}"
    return out.strip()


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "nonce-missing"
    print(f"NONCE={nonce}")
    for domain in DOMAINS:
        print(f"\n## {domain}")
        try:
            print("getaddrinfo:", sorted({x[4][0] for x in socket.getaddrinfo(domain, None)}))
        except Exception as e:
            print("getaddrinfo ERR", e)
        for rtype in RECORD_TYPES:
            out = run(["dig", "+short", rtype, domain])
            if out:
                print(f"[{rtype}]\n{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
