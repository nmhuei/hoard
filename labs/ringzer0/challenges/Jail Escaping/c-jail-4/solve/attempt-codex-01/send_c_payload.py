#!/usr/bin/env python3
import argparse
import time

import paramiko


def read_until(chan, marker, timeout=12):
    data = b""
    deadline = time.time() + timeout
    marker_b = marker.encode()
    while time.time() < deadline:
        if chan.recv_ready():
            data += chan.recv(4096)
            if marker_b in data:
                break
        else:
            time.sleep(0.05)
    return data.decode("utf-8", "replace")


def read_quiet(chan, timeout=12):
    data = b""
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        if chan.recv_ready():
            data += chan.recv(4096)
            last = time.time()
        elif last and time.time() - last > 0.5:
            break
        else:
            time.sleep(0.05)
    return data.decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", required=True)
    ap.add_argument("--password", required=True)
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--payload-file", required=True)
    args = ap.parse_args()

    with open(args.payload_file, "r", encoding="utf-8") as f:
        payload = f.read()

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
    print(read_until(chan, "Your C code:"), end="")
    chan.send(payload)
    if not payload.endswith("\n"):
        chan.send("\n")
    chan.send("DONE\n")
    print(read_quiet(chan), end="")
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
