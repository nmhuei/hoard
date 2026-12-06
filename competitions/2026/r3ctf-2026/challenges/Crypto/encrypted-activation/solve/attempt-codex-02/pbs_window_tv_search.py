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


def exact_lwe0(sk, m):
    rng = random.Random(0xCE17E2 + m)
    a = [rng.getrandbits(64) for _ in range(ev.Lvl0_n)]
    b = ev.DELTA * (m % ev.P)
    for ai, si in zip(a, sk.lvl0):
        b = ev.u64(b + ai * si)
    return ev.LWE(a, b)


def texp(x):
    return ((x * (2 * ev.n) + (1 << 63)) >> 64) % (2 * ev.n)


def set_monomial(poly, exp, coeff):
    exp %= 2 * ev.n
    if exp >= ev.n:
        poly[exp - ev.n] = ev.u64(-coeff)
    else:
        poly[exp] = ev.u64(coeff)


def make_window_tv(vals, idx_sign, radius):
    tv = [0] * ev.n
    for m, v in enumerate(vals):
        center = texp(ev.DELTA * m)
        for d in range(-radius, radius + 1):
            set_monomial(tv, idx_sign * (center + d), ev.DELTA * (v % ev.P))
    return tv


def blind_variant(tv, c0, bsk):
    # Use the best theoretical sign tuple from the trace: idx_sign=-1,
    # init=+b, ai=-a, diff=(rot-acc), add external product.
    acc = ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, texp(c0.b)))
    for ai, row in zip(c0.a, bsk.rows):
        aa = (-texp(ai)) % (2 * ev.n)
        if aa == 0:
            continue
        rot = ev.glwe_monomial_mul(acc, aa)
        prod = ev.external_product(row, ev.glwe_sub(rot, acc))
        acc = ev.glwe_add(acc, prod)
    return ev.sample_extract(acc)


def main():
    ev.poly_mul_signed = np_poly_mul_signed
    print("keygen", flush=True)
    sk, bsk, _ = fhe.keygen()
    tmp = HERE / "tmp-pbs-window"
    tmp.mkdir(exist_ok=True)
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    vals = [0, 1, 2, 3, 4]
    lines = []
    for radius in [0, 1, 2, 4, 8, 16, 32, 64]:
        tv = make_window_tv(vals, -1, radius)
        got = []
        for m in range(5):
            out = blind_variant(tv, exact_lwe0(sk, m), ebsk)
            got.append(ev.decode_digit(sk.lvl1, out))
        score = sum(a == b for a, b in zip(got, vals))
        line = f"radius={radius} score={score}/5 got={got}"
        print(line, flush=True)
        lines.append(line)
        if score == 5:
            break
    (HERE / "pbs_window_tv_search_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
