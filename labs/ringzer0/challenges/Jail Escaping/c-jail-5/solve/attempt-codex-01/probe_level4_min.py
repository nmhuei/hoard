#!/usr/bin/env python3
from cjail_recon import run_payload, show

PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"

PAYLOADS = {
    "printf_plain": 'printf("A");',
    "puts_plain": 'puts("A");',
    "trigraph_include": '??=include "x"',
    "digraph_include": '%:include "x"',
    "open64_literal_rel": 'char b(99);int fd=open64("x",0);',
}

for name, payload in PAYLOADS.items():
    show(name, run_payload("level4", PASSWORD, 10257, payload, wait=1.5))
