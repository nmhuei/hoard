#!/usr/bin/env python3
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "inputs"))
sys.path.insert(0, str(HERE.parent / "attempt-codex-01"))
import fhe_core as fhe  # noqa: E402
import eval_core as ev  # noqa: E402


def exact_lwe0(sk, m):
    rng = random.Random(0xEA500 + m)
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


def make_centers_tv(vals, idx_sign):
    tv = [0] * ev.n
    for m, v in enumerate(vals):
        set_monomial(tv, idx_sign * texp(ev.DELTA * m), ev.DELTA * (v % ev.P))
    return tv


def blind_variant(tv, c0, bsk, init_sign, ai_sign, diff_order, ext_sign):
    acc = ev.GLWE([[0] * ev.n for _ in range(ev.k)], ev.monomial_mul(tv, init_sign * texp(c0.b)))
    for ai, row in zip(c0.a, bsk.rows):
        aa = (ai_sign * texp(ai)) % (2 * ev.n)
        if aa == 0:
            continue
        rot = ev.glwe_monomial_mul(acc, aa)
        diff = ev.glwe_sub(rot, acc) if diff_order == "rot-acc" else ev.glwe_sub(acc, rot)
        prod = ev.external_product(row, diff)
        acc = ev.glwe_add(acc, prod) if ext_sign == "add" else ev.glwe_sub(acc, prod)
    return ev.sample_extract(acc)


def main():
    tmp = HERE / "tmp-pbs-reduced"
    tmp.mkdir(exist_ok=True)
    print("keygen", flush=True)
    sk, bsk, _ = fhe.keygen()
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    vals = [0, 1, 2, 3, 4]
    candidates = [(-1, 1), (1, -1)]  # (idx_sign, init_sign) from no-BSK prefilter.
    lines = []
    for idx_sign, init_sign in candidates:
        tv = make_centers_tv(vals, idx_sign)
        for ai_sign in [-1, 1]:
            for diff_order in ["rot-acc", "acc-rot"]:
                for ext_sign in ["add", "sub"]:
                    got = []
                    for m in range(5):
                        out = blind_variant(tv, exact_lwe0(sk, m), ebsk, init_sign, ai_sign, diff_order, ext_sign)
                        got.append(ev.decode_digit(sk.lvl1, out))
                    score = sum(a == b for a, b in zip(got, vals))
                    line = f"score={score}/5 idx_sign={idx_sign} init_sign={init_sign} ai_sign={ai_sign} diff={diff_order} ext={ext_sign} got={got}"
                    lines.append(line)
                    print(line, flush=True)
    (HERE / "pbs_reduced_search_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
