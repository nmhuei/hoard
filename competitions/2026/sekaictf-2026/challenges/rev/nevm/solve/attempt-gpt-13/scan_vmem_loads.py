#!/usr/bin/env python3
"""Heuristic scan for VM memory load addresses.

Looks for the common generated pattern:
  const ra, I; const rb, J; xor ra,ra,rb; ...; VMLOAD ra
and reports recovered concrete addresses. This is intentionally conservative:
addresses absent from the report are not proof of dynamic addressing.
"""
from __future__ import annotations
from collections import Counter
from vm_utils import load_context

LOAD_OPS_BY_CHAL = {
    1: {0x120},
    2: {0x125, 0x120},
    3: {0x120},
    4: {0x12d, 0x120},
}

def scan(chal: int):
    code, meta, base, recs, const = load_context(chal)
    out = []
    load_ops = LOAD_OPS_BY_CHAL.get(chal, {0x120})
    for i, (y, fs, h) in enumerate(recs):
        if fs[0] not in load_ops:
            continue
        addr_reg = fs[2]
        addr = None
        src = None
        for j in range(max(0, i - 10), i):
            yj, fj, hj = recs[j]
            if fj[0] != 0x005 or fj[1] != addr_reg:
                continue
            a, b = fj[2], fj[3]
            ca = cb = None
            for k in range(max(0, j - 6), j):
                yk, fk, hk = recs[k]
                if fk[0] == 0x002 and fk[1] == a:
                    ca = const(fk[6])
                if fk[0] == 0x002 and fk[1] == b:
                    cb = const(fk[6])
            if ca is not None and cb is not None:
                addr = ca ^ cb
                src = (yj, a, b)
        if addr is not None:
            out.append((y, fs[0], addr, src))
    return out

def main():
    for chal in range(1, 5):
        rows = scan(chal)
        ctr = Counter(addr for _, _, addr, _ in rows)
        print(f"chal {chal}: recovered {len(rows)} immediate-address VMLOADs, {len(ctr)} unique")
        for addr, cnt in ctr.most_common(16):
            print(f"  {addr:#x}: {cnt}")
        print()

if __name__ == '__main__':
    main()
