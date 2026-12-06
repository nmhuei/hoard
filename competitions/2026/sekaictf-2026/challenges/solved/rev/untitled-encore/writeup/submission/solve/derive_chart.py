#!/usr/bin/env python3
from z3 import *

N = 20
K1 = 0x119DE1F3
K2 = 0x45D9F3B
INIT0, INIT4, INIT8 = 0x6D697275, 0x6E656E65, 0x6B616E61
MAGIC0, MAGIC4, MAGIC8, MAGICC = 0xD75245E2, 0x3BBE10E9, 0x3C500F48, 0x01EBD885
LANE_SUMS = [0x38, 0x22, 0x36, 0x21, 0x41]
KIND_SUMS = [0x61, 0x49, 0x3C]

CMDS = [
    (0x21, 0x00, 0x25, 0x1D), (0x21, 0x01, 0x00, 0xCE),
    (0x21, 0x02, 0x39, 0x40), (0x21, 0x03, 0x04, 0x63),
    (0x21, 0x04, 0x1D, 0x74), (0x21, 0x05, 0x6A, 0xB6),
    (0x21, 0x06, 0xE5, 0xC3), (0x21, 0x07, 0x7F, 0x58),
    (0x21, 0x08, 0x28, 0xD5), (0x21, 0x09, 0x00, 0xEA),
    (0x21, 0x0A, 0x00, 0x0A), (0x21, 0x0B, 0x00, 0xF6),
    (0x44, 0x10, 0x04, 0x49), (0x44, 0x09, 0xC1, 0xE1),
    (0x44, 0x12, 0x71, 0x66), (0x44, 0x13, 0x26, 0xCA),
    (0x44, 0x02, 0x33, 0x79), (0x44, 0x0F, 0x12, 0xA7),
    (0x44, 0x06, 0xE1, 0x80), (0x44, 0x08, 0xCA, 0x44),
    (0x44, 0x11, 0xCC, 0x85), (0x44, 0x0B, 0x9A, 0x0C),
    (0x44, 0x04, 0x7C, 0x91), (0x44, 0x00, 0x13, 0x66),
    (0x44, 0x03, 0x26, 0x46), (0x44, 0x05, 0xD2, 0xB0),
    (0x44, 0x0E, 0x13, 0x90), (0x44, 0x07, 0xE4, 0x43),
    (0x44, 0x0A, 0xE4, 0x60), (0x44, 0x0D, 0x50, 0x16),
    (0x44, 0x0C, 0xF4, 0x48), (0x44, 0x01, 0x1F, 0x65),
]


def m32(x):
    return x & 0xFFFFFFFF


def tbl(key, mapping):
    items = list(mapping.items())
    res = BitVecVal(items[0][1] & 0xFFFFFFFF, 32)
    for val, out in items[1:]:
        res = If(key == val, BitVecVal(out & 0xFFFFFFFF, 32), res)
    return res


def rotl_sel(x, amt, possible):
    vals = sorted(set(v & 31 for v in possible))
    res = RotateLeft(x, vals[0])
    for val in vals[1:]:
        res = If(amt == val, RotateLeft(x, val), res)
    return res


def parse_constraints(s, lane, kind, flick, b1, b7):
    off0 = BitVecVal(INIT0, 32)
    off4 = BitVecVal(INIT4, 32)
    off8 = BitVecVal(INIT8, 32)
    offc = BitVecVal(0, 32)
    lane_sum = [BitVecVal(0, 16) for _ in range(5)]
    kind_sum = [BitVecVal(0, 16) for _ in range(3)]
    acc = BitVecVal(0, 32)
    byte0 = []

    for i in range(N):
        l, k, f, b, top = lane[i], kind[i], flick[i], b1[i], b7[i]
        s.add(ULE(l, 4), ULE(k, 2), ULE(f, 1), ULE(top, 1), UGE(b, 3), ULE(b, 16))
        par = (l - BitVecVal(i, 32)) & 1
        b0 = l | (k << 3) | (f << 5) | (par << 6) | (top << 7)
        byte0.append(b0)

        u9 = tbl(b, {v: v * 0x78 for v in range(3, 17)}) + acc + ((BitVecVal(i, 32) ^ l) & 3)
        acc = u9

        amt0 = ((k + 1) * 3 + f) & 0x1F
        b1k1 = tbl(b, {v: m32(v * K1) for v in range(3, 17)})
        lane_k2 = tbl(l, {v: m32((v + 1) * K2) for v in range(5)})
        off0 = rotl_sel(b1k1 + BitVecVal(i, 32) + lane_k2 + off0, amt0,
                        [((kk + 1) * 3 + ff) & 31 for kk in range(3) for ff in range(2)])

        amt1 = (l + BitVecVal(i, 32)) & 0x1F
        u16 = (b << 24) | (b0 << 16) | (u9 & 0xFFFF)
        off4 = off4 ^ rotl_sel(u16, amt1, [(ll + i) & 31 for ll in range(5)])

        mul = tbl(k * 2 + f, {kk * 2 + ff: (kk + 0x11) * (ff + 3) for kk in range(3) for ff in range(2)})
        off8 = off8 + mul + (off4 ^ off0)

        q = BitVec(f"q{i}", 32)
        r = BitVec(f"r{i}", 32)
        s.add(u9 == q * 0x78 + r, ULT(r, 0x78))
        e = q + tbl(l, {v: v * 5 for v in range(5)}) + k
        mm = BitVec(f"mm{i}", 32)
        ee = BitVec(f"ee{i}", 32)
        s.add(e == mm * 25 + ee, ULT(ee, 25))
        offc = offc | (BitVecVal(1, 32) << ee)

        add_l = Extract(15, 0, f * 5 + k * 3 + par + b)
        for li in range(5):
            lane_sum[li] = If(l == li, lane_sum[li] + add_l, lane_sum[li])
        add_k = Extract(15, 0, BitVecVal(i & 3, 32) + l + b)
        for ki in range(3):
            kind_sum[ki] = If(k == ki, kind_sum[ki] + add_k, kind_sum[ki])

    s.add(off0 == MAGIC0, off4 == MAGIC4, off8 == MAGIC8, offc == MAGICC)
    for i, target in enumerate(LANE_SUMS):
        s.add(lane_sum[i] == target)
    for i, target in enumerate(KIND_SUMS):
        s.add(kind_sum[i] == target)
    return byte0


def vm44_constraints(s, byte0, b1):
    header = [0x25, 0x00, 0x39, 0x04, 0x1D, 0x6A, 0xE5, 0x7F, 0x28, 0x00, 0x00, 0x00]
    st = BitVecVal(0x31C3F00D, 32)
    for op, a, b, c in CMDS:
        if op == 0x21:
            assert header[a] == b
            st = (st + BitVecVal(b, 32)) ^ BitVecVal(c, 32)
            st = st * BitVecVal(0x21, 32) + BitVecVal(a, 32)
        elif op == 0x44:
            note0 = byte0[a]
            note1 = b1[a]
            t = (note1 * 0x1F + note0 * 0x11 + st + BitVecVal(a * 0x49, 32)) & 0xFFFF
            chk = ((LShR(t, 8) ^ t) & 0xFF)
            s.add(chk == BitVecVal(b, 32))
            st = (st ^ t) + ((note0 << 8) | note1) + chk
            st = RotateLeft(st, (a & 7) + 1)
            s.add((st & 0xFF) == BitVecVal(c, 32))
        else:
            raise AssertionError(op)


def main():
    s = Solver()
    s.set("timeout", 180000)
    lane = [BitVec(f"L{i}", 32) for i in range(N)]
    kind = [BitVec(f"K{i}", 32) for i in range(N)]
    flick = [BitVec(f"F{i}", 32) for i in range(N)]
    b1 = [BitVec(f"B{i}", 32) for i in range(N)]
    b7 = [BitVec(f"Top{i}", 32) for i in range(N)]
    byte0 = parse_constraints(s, lane, kind, flick, b1, b7)
    vm44_constraints(s, byte0, b1)

    n = 0
    while n < 5 and s.check() == sat:
        m = s.model()
        chart = bytearray()
        rows = []
        for i in range(N):
            b0v = m.eval(byte0[i]).as_long() & 0xFF
            b1v = m.eval(b1[i]).as_long() & 0xFF
            chart += bytes([b0v, b1v])
            rows.append((i, b0v, b1v, m.eval(lane[i]).as_long(), m.eval(kind[i]).as_long(),
                         m.eval(flick[i]).as_long(), m.eval(b7[i]).as_long()))
        print(chart.hex())
        for row in rows:
            print("note", row)
        print()
        n += 1
        s.add(Or([byte0[i] != m.eval(byte0[i]) for i in range(N)] + [b1[i] != m.eval(b1[i]) for i in range(N)]))
    if n == 0:
        print("no-solution")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
