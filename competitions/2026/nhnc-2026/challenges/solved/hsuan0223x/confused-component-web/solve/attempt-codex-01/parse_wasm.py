#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path


OPNAMES = {
    0x00: "unreachable",
    0x01: "nop",
    0x02: "block",
    0x03: "loop",
    0x04: "if",
    0x05: "else",
    0x0B: "end",
    0x0C: "br",
    0x0D: "br_if",
    0x0F: "return",
    0x10: "call",
    0x1A: "drop",
    0x1B: "select",
    0x20: "local.get",
    0x21: "local.set",
    0x22: "local.tee",
    0x23: "global.get",
    0x24: "global.set",
    0x28: "i32.load",
    0x2D: "i32.load8_u",
    0x36: "i32.store",
    0x3F: "memory.size",
    0x40: "memory.grow",
    0x41: "i32.const",
    0x45: "i32.eqz",
    0x46: "i32.eq",
    0x47: "i32.ne",
    0x48: "i32.lt_s",
    0x49: "i32.lt_u",
    0x4A: "i32.gt_s",
    0x4B: "i32.gt_u",
    0x4C: "i32.le_s",
    0x4D: "i32.le_u",
    0x4E: "i32.ge_s",
    0x4F: "i32.ge_u",
    0x6A: "i32.add",
    0x6B: "i32.sub",
    0x6C: "i32.mul",
    0x6D: "i32.div_s",
    0x6E: "i32.div_u",
    0x6F: "i32.rem_s",
    0x70: "i32.rem_u",
    0x71: "i32.and",
    0x72: "i32.or",
    0x73: "i32.xor",
    0x74: "i32.shl",
    0x75: "i32.shr_s",
    0x76: "i32.shr_u",
    0x77: "i32.rotl",
    0x78: "i32.rotr",
}


def uleb(data: bytes, off: int) -> tuple[int, int]:
    result = 0
    shift = 0
    while True:
        b = data[off]
        off += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result, off
        shift += 7


def sleb(data: bytes, off: int, bits: int = 32) -> tuple[int, int]:
    result = 0
    shift = 0
    while True:
        b = data[off]
        off += 1
        result |= (b & 0x7F) << shift
        shift += 7
        if not (b & 0x80):
            if shift < bits and (b & 0x40):
                result |= -(1 << shift)
            return result, off


def name(data: bytes, off: int) -> tuple[str, int]:
    n, off = uleb(data, off)
    return data[off : off + n].decode("utf-8", "replace"), off + n


def dump_module(data: bytes) -> None:
    assert data[:4] == b"\0asm"
    off = 8
    funcs: list[int] = []
    exports = []
    code_bodies = []
    print(f"size={len(data)}")
    while off < len(data):
        sid = data[off]
        off += 1
        size, off = uleb(data, off)
        end = off + size
        sec = data[off:end]
        print(f"\nsection id={sid} size={size} start=0x{off:x}")
        p = off
        if sid == 0:
            n, p2 = name(data, p)
            print(f"  custom name={n!r}")
        elif sid == 1:
            cnt, p = uleb(data, p)
            print(f"  types={cnt}")
            for i in range(cnt):
                form = data[p]; p += 1
                argc, p = uleb(data, p)
                args = data[p:p+argc]; p += argc
                resc, p = uleb(data, p)
                res = data[p:p+resc]; p += resc
                print(f"    type[{i}] form=0x{form:02x} args={args.hex()} res={res.hex()}")
        elif sid == 3:
            cnt, p = uleb(data, p)
            funcs = []
            for _ in range(cnt):
                t, p = uleb(data, p)
                funcs.append(t)
            print(f"  funcs typeidx={funcs}")
        elif sid == 5:
            cnt, p = uleb(data, p)
            print(f"  memories={cnt} raw={data[p:end].hex()}")
        elif sid == 7:
            cnt, p = uleb(data, p)
            print(f"  exports={cnt}")
            for _ in range(cnt):
                nm, p = name(data, p)
                kind = data[p]; p += 1
                idx, p = uleb(data, p)
                exports.append((nm, kind, idx))
                print(f"    {nm!r} kind={kind} idx={idx}")
        elif sid == 10:
            cnt, p = uleb(data, p)
            print(f"  code count={cnt}")
            for i in range(cnt):
                bsz, p = uleb(data, p)
                body_start = p
                body = data[p:p+bsz]
                p += bsz
                code_bodies.append(body)
                print(f"    body[{i}] size={bsz} at=0x{body_start:x}")
        elif sid == 11:
            cnt, p = uleb(data, p)
            print(f"  data count={cnt}")
            for i in range(cnt):
                mode, p = uleb(data, p)
                print(f"    seg[{i}] mode={mode}")
                # active memory 0 expression
                expr = []
                while data[p] != 0x0B:
                    expr.append(data[p]); p += 1
                expr.append(data[p]); p += 1
                n, p = uleb(data, p)
                print(f"      expr={bytes(expr).hex()} bytes={n} data={data[p:p+n]!r}")
                p += n
        off = end

    for i, body in enumerate(code_bodies):
        print(f"\nDISASM body[{i}]")
        p = 0
        local_count, p = uleb(body, p)
        print(f"  locals groups={local_count}")
        for _ in range(local_count):
            n, p = uleb(body, p)
            t = body[p]; p += 1
            print(f"    {n} of 0x{t:02x}")
        depth = 0
        while p < len(body):
            loc = p
            op = body[p]; p += 1
            nm = OPNAMES.get(op, f"op_0x{op:02x}")
            imm = ""
            if op in (0x02, 0x03, 0x04):
                bt = body[p]; p += 1
                imm = f"0x{bt:02x}"
                depth += 1
            elif op in (0x0C, 0x0D, 0x10, 0x20, 0x21, 0x22, 0x23, 0x24):
                v, p = uleb(body, p)
                imm = str(v)
            elif op == 0x41:
                v, p = sleb(body, p)
                imm = str(v)
            elif op in (0x28, 0x2D, 0x36):
                align, p = uleb(body, p)
                offset, p = uleb(body, p)
                imm = f"align={align} offset={offset}"
            elif op in (0x3F, 0x40):
                z = body[p]; p += 1
                imm = str(z)
            if op == 0x0B:
                depth = max(0, depth - 1)
            print(f"  {loc:04x}: {'  '*depth}{nm} {imm}".rstrip())


if __name__ == "__main__":
    path = Path(sys.argv[1])
    dump_module(path.read_bytes())
