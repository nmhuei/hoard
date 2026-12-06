#!/usr/bin/env python3
# Fast Reactions - BoroCTF Pwn
# Server prompts "Please enter 0x<N> characters!" with a random N each round.
# You must send a full LINE of exactly N chars (N bytes + newline) fast enough.
# Sending exactly N bytes WITHOUT a newline leaves the line read blocking -> no win.
import re
from pwn import *

context.log_level = "info"
HOST, PORT = "tnkemaq46125.boroctf.com", 56354

r = remote(HOST, PORT)
data = r.recvline(timeout=10)
m = re.search(rb"enter (0x[0-9a-fA-F]+) characters", data)
n = int(m.group(1), 0)
log.info("N = %#x (%d)", n, n)
r.send(b"A" * n + b"\n")          # exactly N chars + newline, sent immediately
resp = r.recvall(timeout=5)
print(resp.decode(errors="replace"))
m = re.search(r"boroCTF\{[^}]*\}", resp.decode(errors="replace"))
if m:
    log.success("FLAG: %s", m.group(0))
