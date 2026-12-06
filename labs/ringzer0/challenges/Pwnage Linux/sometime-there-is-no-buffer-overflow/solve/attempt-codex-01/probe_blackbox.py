#!/usr/bin/env python3
import subprocess
import time

HOST = "challenges.ringzer0ctf.com"
PORT = "10162"
USER = "pwnme"
PASS = "6Kohr84Vsa"

BASE = [
    "sshpass", "-p", PASS, "ssh",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=/dev/null",
    "-o", "LogLevel=ERROR",
    "-p", PORT, f"{USER}@{HOST}",
]

def run(payload: bytes, timeout=5):
    p = subprocess.Popen(
        BASE + ["./pwn"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        out, err = p.communicate(payload, timeout=timeout)
    except subprocess.TimeoutExpired:
        p.kill()
        out, err = p.communicate()
    return p.returncode, out, err

def show(name, payload):
    rc, out, err = run(payload)
    print(f"===== {name} len={len(payload)} rc={rc} =====")
    print("--- stdout ---")
    print(out.decode("latin-1", errors="replace"))
    print("--- stderr ---")
    print(err.decode("latin-1", errors="replace"))

def main():
    cases = {
        "empty": b"",
        "newline": b"\n",
        "short": b"AAAA\n",
        "fmt": b"%p %p %p %p %p %p %p %p\n",
        "long64": b"A"*64 + b"\n",
        "long512": b"B"*512 + b"\n",
        "int0": b"0\n",
        "int1": b"1\n",
        "neg1": b"-1\n",
        "two_lines": b"AAAA\nBBBB\n",
    }
    for name, payload in cases.items():
        show(name, payload)
        time.sleep(0.2)

if __name__ == "__main__":
    main()
