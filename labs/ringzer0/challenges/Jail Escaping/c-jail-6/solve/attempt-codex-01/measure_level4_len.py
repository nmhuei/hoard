#!/usr/bin/env python3
from probe_chain import run_payload

USER = "level4"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"
PORT = 10257


def main():
    for n in (20, 40, 60, 80, 100, 120, 140, 160, 180):
        src = 'puts("' + "A" * n + '");'
        out = run_payload(USER, PASSWORD, PORT, src, wait=1.0)
        verdict = "toolong" if "too long" in out else "restricted" if "Restricted" in out else "compiled" if "Executing" in out else "other"
        print(n, len(src), verdict)


if __name__ == "__main__":
    main()
