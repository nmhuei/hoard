#!/usr/bin/env python3
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "attempt-codex-01"))
import eval_core as ev  # noqa: E402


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
    if mode == "centers":
        for m, v in enumerate(vals):
            exp = texp(ev.DELTA * m, "round")
            set_monomial(tv, idx_sign * exp + offset, ev.DELTA * (v % ev.P))
    elif mode == "interval":
        for pos in range(2 * ev.n):
            m = ((pos * ev.P + ev.n) // (2 * ev.n)) % ev.P
            set_monomial(tv, idx_sign * pos + offset, ev.DELTA * (vals[m] % ev.P))
    return tv


def decode_phase(c):
    return ((c * ev.P + (ev.Q >> 1)) >> ev.Q_BITS) % ev.P


def main():
    vals = [0, 1, 2, 3, 4]
    hits = []
    for tv_mode in ["centers", "interval"]:
        for idx_sign in [-1, 1]:
            for offset in range(-8, 9):
                for exp_mode in ["round", "floor", "ceil"]:
                    for init_sign in [-1, 1]:
                        tv = make_tv(vals, tv_mode, idx_sign, offset)
                        got = []
                        for m in range(5):
                            body = ev.monomial_mul(tv, init_sign * texp(ev.DELTA * m, exp_mode))
                            got.append(decode_phase(body[0]))
                        if got == vals:
                            hits.append((tv_mode, idx_sign, offset, exp_mode, init_sign, got))
    out = "\n".join(map(str, hits)) + "\n"
    Path("pbs_tv_prefilter_report.txt").write_text(out, encoding="utf-8")
    print(f"hits={len(hits)}")
    print(out)


if __name__ == "__main__":
    main()
