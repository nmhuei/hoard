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
    rng = random.Random(0xB11D000 + m)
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


def make_tv(vals, idx_sign):
    tv = [0] * ev.n
    for m, v in enumerate(vals):
        set_monomial(tv, idx_sign * texp(ev.DELTA * m), ev.DELTA * (v % ev.P))
    return tv


def glwe_decrypt_poly(sk, g):
    phase = g.b[:]
    polys = [sk.lvl1[i * ev.n : (i + 1) * ev.n] for i in range(ev.k)]
    for a_poly, s_poly in zip(g.a, polys):
        prod = ev.poly_mul(a_poly, s_poly)
        phase = [ev.u64(x - y) for x, y in zip(phase, prod)]
    return phase


def decode(x):
    return ((x * ev.P + (ev.Q >> 1)) >> ev.Q_BITS) % ev.P


def blind_glwe(tv, c0, bsk, init_sign, ai_sign, diff_order, ext_sign):
    acc = ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, init_sign * texp(c0.b)))
    for ai, row in zip(c0.a, bsk.rows):
        aa = (ai_sign * texp(ai)) % (2 * ev.n)
        if aa == 0:
            continue
        rot = ev.glwe_monomial_mul(acc, aa)
        diff = ev.glwe_sub(rot, acc) if diff_order == "rot-acc" else ev.glwe_sub(acc, rot)
        prod = ev.external_product(row, diff)
        acc = ev.glwe_add(acc, prod) if ext_sign == "add" else ev.glwe_sub(acc, prod)
    return acc


def main():
    ev.poly_mul_signed = np_poly_mul_signed
    print("keygen", flush=True)
    sk, bsk, _ = fhe.keygen()
    tmp = HERE / "tmp-blind-trace"
    tmp.mkdir(exist_ok=True)
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    vals = [0, 1, 2, 3, 4]
    variants = [
        ("best_old", -1, 1, -1, "rot-acc", "add"),
        ("dual_best", 1, -1, 1, "rot-acc", "add"),
    ]
    lines = []
    for name, idx_sign, init_sign, ai_sign, diff_order, ext_sign in variants:
        tv = make_tv(vals, idx_sign)
        for m in range(5):
            c0 = exact_lwe0(sk, m)
            acc = blind_glwe(tv, c0, ebsk, init_sign, ai_sign, diff_order, ext_sign)
            dec = glwe_decrypt_poly(sk, acc)
            got0 = decode(dec[0])
            expected_poly = ev.monomial_mul(tv, init_sign * texp(ev.DELTA * m))
            decoded_match = sum(decode(a) == decode(b) for a, b in zip(dec, expected_poly))
            best_coeff = max(range(ev.n), key=lambda i: abs(ev.centered(dec[i])))
            line = f"{name} m={m} got0={got0} expected0={decode(expected_poly[0])} decoded_match={decoded_match}/{ev.n} best_coeff={best_coeff} best_dec={decode(dec[best_coeff])}"
            lines.append(line)
            print(line, flush=True)
    (HERE / "blind_trace_audit_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
