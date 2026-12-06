#!/usr/bin/env python3
import argparse
import select
import sys
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10228
USER = "level1"
PASSWORD = "level1"


def drain(chan, quiet=0.5, limit=20.0):
    deadline = time.time() + limit
    quiet_deadline = time.time() + quiet
    out = b""
    while time.time() < deadline and time.time() < quiet_deadline:
        r, _, _ = select.select([chan], [], [], 0.1)
        if chan in r and chan.recv_ready():
            chunk = chan.recv(8192)
            if not chunk:
                break
            out += chunk
            quiet_deadline = time.time() + quiet
        if chan.exit_status_ready():
            quiet_deadline = min(quiet_deadline, time.time() + 0.2)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("payload_file")
    args = parser.parse_args()
    payload = open(args.payload_file, "r", encoding="utf-8").read()

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
    )
    chan = client.invoke_shell(width=180, height=50)
    sys.stdout.buffer.write(drain(chan, quiet=1.0))
    chan.send(payload)
    if not payload.endswith("\n"):
        chan.send("\n")
    chan.send("DONE\n")
    sys.stdout.buffer.write(drain(chan, quiet=2.0, limit=25.0))
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
