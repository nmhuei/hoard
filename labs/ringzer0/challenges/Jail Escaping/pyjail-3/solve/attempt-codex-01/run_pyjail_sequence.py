#!/usr/bin/env python3
import argparse
import sys

import pexpect


def send_payload(child, payload):
    for line in payload.splitlines() or [""]:
        child.sendline(line)
        child.expect(r">\s*$")
    child.sendline("")
    child.expect(r">\s*$", timeout=8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", required=True)
    ap.add_argument("--password", required=True)
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("payloads", nargs="+")
    args = ap.parse_args()

    cmd = (
        f"ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null "
        f"-o PubkeyAuthentication=no -o PreferredAuthentications=password "
        f"-p {args.port} {args.user}@challenges.ringzer0ctf.com"
    )
    child = pexpect.spawn(cmd, encoding="utf-8", timeout=15)
    child.logfile = sys.stdout
    i = child.expect([r"[Pp]assword:", r"continue connecting", pexpect.EOF, pexpect.TIMEOUT])
    if i == 1:
        child.sendline("yes")
        child.expect(r"[Pp]assword:")
    elif i != 0:
        raise SystemExit(f"login prompt failed: index={i}")
    child.sendline(args.password)
    child.expect(r">\s*$")
    for payload in args.payloads:
        print(f"\n=== SUBMIT {payload!r} ===", flush=True)
        send_payload(child, payload)
    child.sendline("quit")
    try:
        child.expect(pexpect.EOF, timeout=3)
    except pexpect.TIMEOUT:
        child.close(force=True)


if __name__ == "__main__":
    main()
