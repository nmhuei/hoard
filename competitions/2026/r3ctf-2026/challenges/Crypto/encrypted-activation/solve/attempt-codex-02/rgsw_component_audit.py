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


def glwe_decrypt_poly(sk, g):
    phase = g.b[:]
    polys = [sk.lvl1[i * ev.n : (i + 1) * ev.n] for i in range(ev.k)]
    for a_poly, s_poly in zip(g.a, polys):
        prod = ev.poly_mul(a_poly, s_poly)
        phase = [ev.u64(x - y) for x, y in zip(phase, prod)]
    return phase


def decode_torus(x):
    return ((x * ev.P + (ev.Q >> 1)) >> ev.Q_BITS) % ev.P


def make_glwe_message(m, coeff=0):
    mu = [0] * ev.n
    mu[coeff] = ev.DELTA * (m % ev.P)
    return mu


def decomp_variant(p, mode):
    bg = 1 << ev.Bgbit
    if mode == "current":
        half = 1 << (ev.Q_BITS - ev.Bgbit - 1)
        vals = [((x + half) >> (ev.Q_BITS - ev.Bgbit)) & (bg - 1) for x in p]
    elif mode == "floor":
        vals = [(x >> (ev.Q_BITS - ev.Bgbit)) & (bg - 1) for x in p]
    elif mode == "ceil":
        vals = [((x + ((1 << (ev.Q_BITS - ev.Bgbit)) - 1)) >> (ev.Q_BITS - ev.Bgbit)) & (bg - 1) for x in p]
    else:
        raise ValueError(mode)
    out = []
    for d in vals:
        if d >= bg // 2:
            d -= bg
        out.append(d)
    return out


def main():
    ev.poly_mul_signed = np_poly_mul_signed
    print("keygen", flush=True)
    sk, bsk, _ = fhe.keygen()
    tmp = HERE / "tmp-rgsw-audit"
    tmp.mkdir(exist_ok=True)
    (tmp / "bsk.bin").write_bytes(fhe.serialize_bsk(bsk))
    ebsk = ev.parse_bsk(tmp / "bsk.bin")
    rng = random.Random(0xA0D17)
    selected = []
    zeros = [i for i, b in enumerate(sk.lvl0) if b == 0][:5]
    ones = [i for i, b in enumerate(sk.lvl0) if b == 1][:5]
    selected.extend(zeros)
    selected.extend(ones)
    lines = []
    for mode in ["current", "floor", "ceil"]:
        ev.decomp_poly = lambda p, mode=mode: decomp_variant(p, mode)
        ok = 0
        total = 0
        for row_idx in selected:
            for msg in [0, 1, 2, 3, 4]:
                mu = make_glwe_message(msg)
                fg = fhe.glwe_encrypt([sk.lvl1[: ev.n], sk.lvl1[ev.n :]], mu, fhe.α1_u64)
                h = ev.GLWE(fg.ã, fg.b̃)
                prod = ev.external_product(ebsk.rows[row_idx], h)
                dec = glwe_decrypt_poly(sk, prod)
                got = decode_torus(dec[0])
                want = (sk.lvl0[row_idx] * msg) % ev.P
                total += 1
                ok += got == want
                if got != want:
                    lines.append(f"mode={mode} row={row_idx} si={sk.lvl0[row_idx]} msg={msg} got={got} want={want} centered0={ev.centered(dec[0])}")
        lines.append(f"SUMMARY mode={mode} ok={ok}/{total}")
        print(lines[-1], flush=True)
    (HERE / "rgsw_component_audit_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
