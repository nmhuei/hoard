#!/usr/bin/env python3
import re
import struct
from pathlib import Path


BODY = Path("solve/attempt-codex-03/gate03/body.bin").read_bytes()
SUMMARY = Path("solve/attempt-codex-03/gate03/summary.txt").read_text()


def val(name, base=0):
    m = re.search(rf"^{name}=(.+)$", SUMMARY, re.M)
    if not m:
        raise KeyError(name)
    s = m.group(1).strip()
    if s.startswith("0x"):
        return int(s, 16)
    if base:
        return int(s, base)
    try:
        return int(s)
    except ValueError:
        return int(s, 16)


def q(off):
    return struct.unpack_from("<Q", BODY, off)[0]


def d(off):
    return struct.unpack_from("<I", BODY, off)[0]


def h(off):
    return struct.unpack_from("<H", BODY, off)[0]


def main():
    stage_q = val("stage_mix", 16) ^ 0x535441474532
    stage_d = None
    stage_w = None
    print(f"expected_q107={stage_q:016x}")
    print(f"declared_copy_off={val('copy_off')}")
    for off in range(0, 32):
        pos = 0x107 - off
        if pos >= 0 and pos + 8 <= len(BODY):
            got = q(pos)
            mark = "<--" if got == stage_q else ""
            print(f"copy_off={off:02d} body[{pos:#x}] q={got:016x} {mark}")
    print("neighbor dwords/words for declared offset")
    off = val("copy_off")
    for heap_off, kind in [(0x107, "q"), (0x10f, "d"), (0x113, "h")]:
        pos = heap_off - off
        if kind == "q":
            got = q(pos)
        elif kind == "d":
            got = d(pos)
        else:
            got = h(pos)
        print(f"heap {heap_off:#x} from body {pos:#x}: {got:x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
