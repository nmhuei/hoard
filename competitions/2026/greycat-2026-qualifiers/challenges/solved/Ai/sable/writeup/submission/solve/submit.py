#!/usr/bin/env python3
"""Submit the proven SABLE payload to the live service and print the flag.

Usage: python3 submit.py            # one shot
       python3 submit.py --wait     # retry every 20s until the service answers
The challenge service reads a JSON payload on stdin and replies with JSON.
Connecting to the challenge's own service to solve it is allowed (it is NOT the
CTFd platform).
"""
import socket, sys, time
from pathlib import Path

HOST, PORT = "challs.nusgreyhats.org", 38267
PAYLOAD = (Path(__file__).resolve().parent / "payload.json").read_bytes()


def attempt():
    s = socket.create_connection((HOST, PORT), timeout=15)
    # The live wrapper accepts TCP before the Python checker is always ready.
    # Give it a short no-banner grace period; sending immediately can get an
    # empty close even though the same payload succeeds a moment later.
    s.settimeout(3)
    pre = b""
    try:
        chunk = s.recv(4096)
        if chunk:
            pre += chunk
    except socket.timeout:
        pass
    s.settimeout(15)
    s.sendall(PAYLOAD)
    try:
        s.shutdown(socket.SHUT_WR)
    except OSError:
        pass
    buf = pre
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            buf += chunk
    except socket.timeout:
        pass
    s.close()
    return buf.decode("utf-8", "replace")


def main():
    wait = "--wait" in sys.argv
    while True:
        try:
            print(attempt())
            return 0
        except (ConnectionRefusedError, socket.timeout, OSError) as e:
            print(f"[service down] {type(e).__name__}: {e}", file=sys.stderr)
            if not wait:
                return 1
            time.sleep(20)


if __name__ == "__main__":
    raise SystemExit(main())
