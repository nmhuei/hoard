#!/usr/bin/env python3
from pwn import remote, context
import os
import re
import time

context.log_level = "error"
HOST = "challenges.ringzer0ctf.com"
PORT = 10109

variants = [
    b"PassC0d3\n",
    b"PassC0d3\r\n",
    b"PassC0d3\x00\n",
    b"PassC0d3\x00\r\n",
    b"PassC0d3\x87\n",
    b"PassC0d3\x87\x00\n",
]

nonce = os.environ.get("VERIFY_NONCE", "variant-probe")
print(f"NONCE:{nonce}")
for v in variants:
    try:
        r = remote(HOST, PORT, timeout=10)
        r.recvuntil(b"Password:", timeout=5)
        r.send(v)
        time.sleep(0.3)
        out = r.recvrepeat(timeout=2)
        r.close()
        text = out.replace(b"\x00", b"").decode("latin1", "replace").replace("\r", "")
        print(f"=== {v!r} ===")
        print(text[:1000])
        m = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", text)
        if m:
            print(f"FLAG:{m.group(0)}")
            raise SystemExit(0)
    except Exception as e:
        print(f"=== {v!r} ERROR {type(e).__name__}: {e} ===")
raise SystemExit(1)
