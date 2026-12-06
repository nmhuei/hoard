#!/usr/bin/env python3
import ast
import math
import re
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def main():
    rows = []
    for c, n in ast.literal_eval(DATA.read_text()):
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append((c, n, (p - 1) * (q - 1)))
    ranked = []
    for e in range(3, 5000, 2):
        vals = []
        ok = 0
        byte_sized = 0
        printable_count = 0
        for c, n, phi in rows:
            if math.gcd(e, phi) != 1:
                vals.append(None)
                continue
            ok += 1
            m = pow(c, pow(e, -1, phi), n)
            vals.append(m)
            if m < 256:
                byte_sized += 1
                if 32 <= m < 127:
                    printable_count += 1
        if ok:
            blob_low = bytes((v or 0) & 0xff for v in vals)
            flag_hit = re.search(rb"NHNC\{[^}]{0,200}\}", blob_low)
            score = printable_count / len(rows) + byte_sized / len(rows)
            ranked.append((score, e, ok, byte_sized, printable_count, printable(blob_low[:160]), flag_hit.group(0).decode() if flag_hit else ""))
    for score, e, ok, byte_sized, printable_count, preview, flag in sorted(ranked, reverse=True)[:80]:
        print(f"score={score:.4f} e={e} ok={ok} byte={byte_sized} printable={printable_count} flag={flag} preview={preview}")


if __name__ == "__main__":
    raise SystemExit(main())
