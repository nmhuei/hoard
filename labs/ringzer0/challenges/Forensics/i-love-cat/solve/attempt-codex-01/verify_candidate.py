#!/usr/bin/env python3
import re
import secrets

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10252
USER = "cat"
PASSWORD = "cat"
FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9]+")


def main() -> int:
    nonce = "verify-" + secrets.token_hex(8)
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
    )
    try:
        command = f"echo {nonce}; cat flag.txt"
        _, stdout, stderr = client.exec_command(command, timeout=12)
        out = stdout.read().decode("utf-8", "replace")
        err = stderr.read().decode("utf-8", "replace")
    finally:
        client.close()
    print(out, end="")
    if err:
        print("[stderr]", err, end="")
    flags = FLAG_RE.findall(out)
    ok = nonce in out and len(flags) == 1
    print(f"\nVERIFY_NONCE={nonce}")
    print(f"VERIFY_REPRODUCED={'yes' if ok else 'no'}")
    if flags:
        print(f"VERIFY_FLAG={flags[0]}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
