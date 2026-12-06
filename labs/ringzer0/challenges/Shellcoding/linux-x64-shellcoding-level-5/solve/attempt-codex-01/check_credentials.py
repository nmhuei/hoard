#!/usr/bin/env python3
from pwn import context, ssh

context.log_level = "error"

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
CANDIDATES = [
    ("level5", "level4"),
    ("level4", "level5"),
]

for user, password in CANDIDATES:
    try:
        s = ssh(user=user, host=HOST, port=PORT, password=password, timeout=8)
        print(f"OK user={user!r} password={password!r}")
        s.close()
    except Exception as exc:
        print(f"FAIL user={user!r} password={password!r}: {exc.__class__.__name__}: {exc}")
