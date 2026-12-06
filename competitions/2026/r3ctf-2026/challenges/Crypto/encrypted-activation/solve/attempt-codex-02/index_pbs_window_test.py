#!/usr/bin/env python3
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "inputs"))
sys.path.insert(0, str(HERE.parent / "attempt-codex-01"))
import fhe_core as fhe  # noqa: E402
import eval_core as ev  # noqa: E402


def np_poly_mul_unsigned(a, b):
    aa = np.array(a, dtype=np.uint64)
    bb = np.array(b, dtype=np.uint64)
    cc = np.convolve(aa, bb).astype(np.uint64)
    out = cc[: ev.n].copy()
    out[: len(cc) - ev.n] -= cc[ev.n :]
    return [int(x) for x in out]


def np_poly_mul_signed(a, b):
    pos = [x if x > 0 else 0 for x in a]
    neg = [-x if x < 0 else 0 for x in a]
    pp = np.array(np_poly_mul_unsigned(pos, b), dtype=np.uint64)
    nn = np.array(np_poly_mul_unsigned(neg, b), dtype=np.uint64)
    return [int(x) for x in (pp - nn)]


def digs(x):
    out = []
    for _ in range(5):
        out.append(x % 4)
        x //= 4
    return out


def texp(x):
    return ((x * (2 * ev.n) + (1 << 63)) >> 64) % (2 * ev.n)


def set_monomial(poly, exp, coeff):
    exp %= 2 * ev.n
    if exp >= ev.n:
        poly[exp - ev.n] = ev.u64(-coeff)
    else:
        poly[exp] = ev.u64(coeff)


def make_index_window_tv(vals, radius):
    tv = [0] * ev.n
    for x, v in enumerate(vals):
        for d in range(-radius, radius + 1):
            set_monomial(tv, -(x + d), ev.DELTA * (v % ev.P))
    return tv


def blind(tv, c0, bsk):
    acc = ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, texp(c0.b)))
    for ai, row in zip(c0.a, bsk.rows):
        aa = (-texp(ai)) % (2 * ev.n)
        if aa == 0:
            continue
        rot = ev.glwe_monomial_mul(acc, aa)
        prod = ev.external_product(row, ev.glwe_sub(rot, acc))
        acc = ev.glwe_add(acc, prod)
    return ev.sample_extract(acc)


def combine_index_ciphertexts(digit_cts):
    acc = ev.LWE([0] * ev.Lvl1_n, 0)
    weight = 1
    for c in digit_cts:
        acc = ev.lwe_add(acc, ev.lwe_scalar_mul(c, weight))
        weight *= 4
    return ev.lwe_scalar_mul(acc, -5 * (ev.Q // (2 * ev.n)))


def main():
    ev.poly_mul_signed = np_poly_mul_signed
    print("keygen", flush=True)
    sk, bsk, ksk = fhe.keygen()
    tmp = HERE / "tmp-index-window"
    tmp.mkdir(exist_ok=True)
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    (tmp / "ksk.bin").write_bytes(fhe.serialize_ksk(ksk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    eksk = ev.parse_ksk(tmp / "ksk.bin")
    vals = [(7 * x + 3) % 5 for x in range(1024)]
    test_xs = [0, 1, 2, 3, 4, 5, 17, 63, 255, 511, 700, 1023]
    lines = []
    for radius in [0, 2, 4, 8, 16, 32, 64, 96, 128]:
        tv = make_index_window_tv(vals, radius)
        got = []
        for x in test_xs:
            cts = []
            for d in digs(x):
                seed, fc = fhe.encrypt_ciphertext(sk, d)
                cts.append(ev.LWE(ev.decompress(seed), fc.b))
            cidx = combine_index_ciphertexts(cts)
            c0 = ev.key_switch(cidx, eksk)
            out = blind(tv, c0, ebsk)
            got.append(ev.decode_digit(sk.lvl1, out))
        want = [vals[x] for x in test_xs]
        score = sum(a == b for a, b in zip(got, want))
        line = f"radius={radius} score={score}/{len(test_xs)} got={got} want={want}"
        print(line, flush=True)
        lines.append(line)
        if score == len(test_xs):
            break
    (HERE / "index_pbs_window_test_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
