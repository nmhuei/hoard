#!/usr/bin/env python3
from itertools import product

SAMPLES = [
    "@AiZi-InniAfdEEErfflEfdErffEElhpEbrEC",
    "@AiZi-InniAfdzEErfllEfdE-rfEElhpEbrEC",
    "@RIVAl1;»3€+)E)*2fLg&1-!E£',p",
    "47fa32cee93e6FLEMAIOCDAMASHM",
]


def bitrev(x):
    return int(f"{x:08b}"[::-1], 2)


def bits_from_bytes(bs, rev=False, inv=False):
    out = ""
    for b in bs:
        if rev:
            b = bitrev(b)
        if inv:
            b ^= 0xFF
        out += f"{b:08b}"
    return out


def pack_bits(bits, offset=0, rev_byte=False, inv=False):
    res = bytearray()
    for i in range(offset, len(bits) - 7, 8):
        chunk = bits[i : i + 8]
        if rev_byte:
            chunk = chunk[::-1]
        b = int(chunk, 2)
        if inv:
            b ^= 0xFF
        res.append(b)
    return bytes(res)


def printable(bs):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in bs)


def main():
    for s in SAMPLES:
        print("==", s)
        raw_variants = []
        for enc in ["latin1", "cp1252", "utf-8"]:
            try:
                raw_variants.append((enc, s.encode(enc)))
            except UnicodeEncodeError:
                pass
        for enc, raw in raw_variants:
            for src_rev, src_inv, off, dst_rev, dst_inv in product([False, True], repeat=5):
                bits = bits_from_bytes(raw, src_rev, src_inv)
                bs = pack_bits(bits, off, dst_rev, dst_inv)
                text = printable(bs)
                if any(k in text for k in ["FLAG", "flag", "CTF", "Trust", "alien"]):
                    print(enc, src_rev, src_inv, off, dst_rev, dst_inv, text)
        print("representative transforms:")
        for enc, raw in raw_variants[:1]:
            for src_rev, src_inv, off, dst_rev, dst_inv in [
                (False, False, 0, True, False),
                (False, True, 0, True, False),
                (False, False, 1, True, False),
                (False, False, 0, False, True),
                (True, False, 0, False, False),
            ]:
                bits = bits_from_bytes(raw, src_rev, src_inv)
                print(src_rev, src_inv, off, dst_rev, dst_inv, printable(pack_bits(bits, off, dst_rev, dst_inv))[:120])


if __name__ == "__main__":
    main()
