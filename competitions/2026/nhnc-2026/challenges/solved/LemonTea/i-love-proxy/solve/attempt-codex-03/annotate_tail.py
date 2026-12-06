#!/usr/bin/env python3
from pathlib import Path


SRC = Path("solve/attempt-codex-02/disasm/main_tail.objdump.txt")
OUT = Path("solve/attempt-codex-03/annotated_tail.txt")

NOTES = {
    0x402f11: "marker_cookie(header struct) feeds first tape/cache stage",
    0x402fb5: "stage-header mismatch -> 0x40319c denied",
    0x402fd8: "stage-header mismatch -> 0x40319c denied",
    0x402ffb: "stage-header mismatch -> 0x40319c denied",
    0x403056: "stage-header loop mismatch -> 0x40319c denied",
    0x4030c7: "cache marker mismatch -> 0x4030dc",
    0x4030d6: "cache marker ok and next pointer absent -> tape loop",
    0x40319c: "diagnostic denied: pre-tape stage failed",
    0x4031fc: "first tape-count bound setup",
    0x40320c: "too many tape entries -> 0x403281",
    0x403242: "tape_stream call for body/control qwords",
    0x403270: "tape loop continue",
    0x40327f: "first tape loop complete -> second tape block",
    0x403281: "diagnostic tape hash failed",
    0x4032fa: "second tape_stream call",
    0x403323: "second tape loop continue",
    0x403349: "marker_cookie in final dispatch material",
    0x4033eb: "final function pointer compare failed -> 0x40344b",
    0x40344b: "diagnostic final function pointer failed",
}


def parse_va(line: str):
    s = line.strip()
    if len(s) < 8 or s[0] not in "0123456789abcdef":
        return None
    try:
        return int(s.split(":", 1)[0], 16)
    except ValueError:
        return None


def main() -> int:
    lines = SRC.read_text().splitlines()
    out = []
    for line in lines:
        out.append(line)
        va = parse_va(line)
        if va in NOTES:
            out.append(f"        ;; {NOTES[va]}")
    OUT.write_text("\n".join(out) + "\n")
    print(OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
