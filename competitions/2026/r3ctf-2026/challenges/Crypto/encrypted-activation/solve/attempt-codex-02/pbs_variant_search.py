#!/usr/bin/env python3
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "inputs"))
sys.path.insert(0, str(HERE.parent / "attempt-codex-01"))

import fhe_core as fhe  # noqa: E402
import eval_core as ev  # noqa: E402


def exact_lwe0(sk, m):
    rng = random.Random(0xEA000 + m)
    a = [rng.getrandbits(64) for _ in range(ev.Lvl0_n)]
    b = ev.DELTA * (m % ev.P)
    for ai, si in zip(a, sk.lvl0):
        b = ev.u64(b + ai * si)
    return ev.LWE(a, b)


def texp(x, mode):
    if mode == "round":
        return ((x * (2 * ev.n) + (1 << 63)) >> 64) % (2 * ev.n)
    if mode == "floor":
        return ((x * (2 * ev.n)) >> 64) % (2 * ev.n)
    if mode == "ceil":
        return ((x * (2 * ev.n) + ev.MASK) >> 64) % (2 * ev.n)
    raise ValueError(mode)


def set_monomial(poly, exp, coeff):
    exp %= 2 * ev.n
    if exp >= ev.n:
        poly[exp - ev.n] = ev.u64(-coeff)
    else:
        poly[exp] = ev.u64(coeff)


def make_tv(vals, mode, idx_sign, offset):
    tv = [0] * ev.n
    # Build by exact phase centers plus nearest-neighbor fill. Sparse center
    # mode helps identify sign/index bugs; interval mode matches real PBS.
    if mode == "centers":
        for m, v in enumerate(vals):
            exp = texp(ev.DELTA * m, "round")
            set_monomial(tv, idx_sign * exp + offset, ev.DELTA * (v % ev.P))
    elif mode == "interval":
        for pos in range(2 * ev.n):
            m = ((pos * ev.P + ev.n) // (2 * ev.n)) % ev.P
            set_monomial(tv, idx_sign * pos + offset, ev.DELTA * (vals[m] % ev.P))
    else:
        raise ValueError(mode)
    return tv


def blind_variant(tv, c0, bsk, exp_mode, init_sign, ai_sign, diff_order, ext_sign):
    acc = ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, init_sign * texp(c0.b, exp_mode)))
    for ai, row in zip(c0.a, bsk.rows):
        aa = (ai_sign * texp(ai, exp_mode)) % (2 * ev.n)
        if aa == 0:
            continue
        rot = ev.glwe_monomial_mul(acc, aa)
        diff = ev.glwe_sub(rot, acc) if diff_order == "rot-acc" else ev.glwe_sub(acc, rot)
        prod = ev.external_product(row, diff)
        acc = ev.glwe_add(acc, prod) if ext_sign == "add" else ev.glwe_sub(acc, prod)
    return ev.sample_extract(acc)


def test_no_bsk(tv, vals, exp_mode, init_sign, sk):
    got = []
    for m in range(5):
        c0 = ev.LWE([0] * ev.Lvl0_n, ev.DELTA * m)
        out = ev.sample_extract(ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, init_sign * texp(c0.b, exp_mode))))
        got.append(ev.decode_digit(sk.lvl1, out))
    return got


def main():
    out_lines = []
    tmp = HERE / "tmp-pbs-variant"
    tmp.mkdir(exist_ok=True)
    print("keygen", flush=True)
    sk, bsk, _ = fhe.keygen()
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    vals = [0, 1, 2, 3, 4]
    best = []
    for tv_mode in ["centers", "interval"]:
        for idx_sign in [-1, 1]:
            for offset in range(-3, 4):
                for exp_mode in ["round", "floor", "ceil"]:
                    for init_sign in [-1, 1]:
                        tv = make_tv(vals, tv_mode, idx_sign, offset)
                        no_bsk = test_no_bsk(tv, vals, exp_mode, init_sign, sk)
                        if no_bsk != vals:
                            continue
                        for ai_sign in [-1, 1]:
                            for diff_order in ["rot-acc", "acc-rot"]:
                                for ext_sign in ["add", "sub"]:
                                    got = []
                                    for m in range(5):
                                        c0 = exact_lwe0(sk, m)
                                        out = blind_variant(tv, c0, ebsk, exp_mode, init_sign, ai_sign, diff_order, ext_sign)
                                        got.append(ev.decode_digit(sk.lvl1, out))
                                    score = sum(a == b for a, b in zip(got, vals))
                                    rec = (score, tv_mode, idx_sign, offset, exp_mode, init_sign, ai_sign, diff_order, ext_sign, got)
                                    best.append(rec)
                                    if score == 5:
                                        out_lines.append(f"EXACT {rec}")
                                        print(out_lines[-1], flush=True)
    best.sort(reverse=True, key=lambda x: x[0])
    out_lines.append("top variants:")
    for rec in best[:40]:
        out_lines.append(str(rec))
    (HERE / "pbs_variant_search_report.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines), flush=True)


if __name__ == "__main__":
    main()
