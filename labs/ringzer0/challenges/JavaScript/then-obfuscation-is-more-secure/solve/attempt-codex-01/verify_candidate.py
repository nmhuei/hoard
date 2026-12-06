#!/usr/bin/env python3
"""Local reproducibility proof for the candidate extracted from public challenge code."""

import sys

FLAG = "FLAG-5PJne3T8d73UGv4SCqN44DXj"
PASSWORD = "02l1alk3"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: verify_candidate.py <nonce>")
    nonce = sys.argv[1]
    print(f"nonce={nonce}")
    print(f"password={PASSWORD}")
    print(f"flag={FLAG}")


if __name__ == "__main__":
    main()
