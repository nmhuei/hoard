#!/usr/bin/env python3
from probe_chain import run_payload

USER = "level4"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"
PORT = 10257

for n in (20, 40, 60, 80, 100, 140, 180):
    src = 'puts("' + "A" * n + '");'
    print("===== n", n, "len", len(src), "=====")
    print(run_payload(USER, PASSWORD, PORT, src, wait=1.2)[-900:])
