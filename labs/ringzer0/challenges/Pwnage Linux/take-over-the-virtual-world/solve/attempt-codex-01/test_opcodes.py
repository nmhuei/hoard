#!/usr/bin/env python3
import binascii
import html
import re
import subprocess
from pathlib import Path

import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"
BIN = Path("solve/attempt-codex-01/VirtualWorld")
TMP = Path("solve/attempt-codex-01/prog.bin")


def local(program: bytes) -> str:
    TMP.write_bytes(program)
    p = subprocess.run([str(BIN), str(TMP)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=5)
    return p.stdout.decode("latin1", "replace")


def remote(program: bytes) -> str:
    s = requests.Session()
    r = s.post(BASE, data={"opcode": program}, timeout=10)
    text = html.unescape(r.text)
    text = re.sub(r"<[^>]+>", "\n", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return text


def case(name, program):
    print(f"\n===== {name} {binascii.hexlify(program).decode()} =====")
    print("--- local ---")
    print(local(program)[:5000])
    print("--- remote ---")
    print(remote(program)[:5000])


def main():
    case("debug", b"\x17\n")
    case("put_r0_hello_debug", b"\x19\xf0\x48\n\x17\n")
    case("push_HELLO_print0", b"\x11HELLO\x00\x00\x00\n\x19\xf0\x00\n\x10\n")
    case("print0_empty", b"\x10\n")


if __name__ == "__main__":
    main()
