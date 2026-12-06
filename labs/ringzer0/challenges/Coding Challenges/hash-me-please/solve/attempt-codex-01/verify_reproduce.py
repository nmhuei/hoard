#!/usr/bin/env python3
import argparse
import secrets
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--expect", required=True)
    parser.add_argument("--nonce", default=None)
    args = parser.parse_args()

    nonce = args.nonce or secrets.token_hex(8)
    proc = subprocess.run(
        [sys.executable, "solve_hash.py"],
        check=False,
        text=True,
        capture_output=True,
        timeout=10,
    )
    print(f"VERIFY_NONCE {nonce}")
    print(proc.stdout, end="")
    if proc.stderr:
        print("STDERR")
        print(proc.stderr, end="")
    ok = proc.returncode == 0 and args.expect in proc.stdout
    print(f"REPRODUCED {str(ok).lower()} EXPECTED {args.expect}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
