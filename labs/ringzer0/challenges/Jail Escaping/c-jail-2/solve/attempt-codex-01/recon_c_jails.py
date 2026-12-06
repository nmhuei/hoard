#!/usr/bin/env python3
import argparse
import time

import paramiko


def read_until_quiet(chan, wait=0.3, limit=65536):
    out = b""
    deadline = time.time() + 8
    quiet_since = None
    while time.time() < deadline and len(out) < limit:
        if chan.recv_ready():
            out += chan.recv(4096)
            quiet_since = time.time()
        elif quiet_since and time.time() - quiet_since >= wait:
            break
        else:
            time.sleep(0.05)
    return out.decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", required=True)
    ap.add_argument("--password", required=True)
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("commands", nargs="*")
    args = ap.parse_args()

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        "challenges.ringzer0ctf.com",
        port=args.port,
        username=args.user,
        password=args.password,
        look_for_keys=False,
        allow_agent=False,
        timeout=10,
        banner_timeout=10,
        auth_timeout=10,
    )
    chan = client.invoke_shell()
    print(read_until_quiet(chan), end="")
    for command in args.commands:
        print(f"\n$ {command}")
        chan.send(command + "\n")
        print(read_until_quiet(chan), end="")
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
