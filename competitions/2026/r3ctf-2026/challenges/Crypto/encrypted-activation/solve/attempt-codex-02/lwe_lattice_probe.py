#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "attempt-codex-01"))
import eval_core as ev  # noqa: E402

from fpylll import GSO, IntegerMatrix, LLL


def cancel_samples(ksk):
    rows = []
    bs = []
    for row in ksk.rows:
        c1, c2 = row[0], row[1]
        rows.append([ev.u64((1 << ev.basebit) * y - x) for x, y in zip(c1.a, c2.a)])
        bs.append(ev.u64((1 << ev.basebit) * c2.b - c1.b))
    return rows, bs


def centered(x):
    x &= ev.MASK
    return x - ev.Q if x >= (1 << 63) else x


def build_basis(A, qbits, wbits):
    # Work on the top qbits by right-shifting. This loses low carry
    # information but makes the q-ary CVP basis small enough for a bounded
    # probe. Lattice vectors are (A*s + q*z, W*s).
    m = len(A)
    n = len(A[0])
    q = 1 << qbits
    shift = ev.Q_BITS - qbits
    W = 1 << wbits
    B = IntegerMatrix(n + m, m + n)
    for i in range(n):
        for r in range(m):
            B[i, r] = int(A[r][i] >> shift)
        B[i, m + i] = W
    for r in range(m):
        B[n + r, r] = q
    return B, W


def validate_key(bits, A_full, b_full, max_abs=1 << 36):
    ok = 0
    mags = []
    for a, b in zip(A_full, b_full):
        acc = 0
        for ai, si in zip(a, bits):
            if si:
                acc = ev.u64(acc + ai)
        mag = abs(centered(acc - b))
        mags.append(mag)
        if mag < max_abs:
            ok += 1
    mags.sort()
    return ok, mags[len(mags) // 2], mags[int(len(mags) * 0.9)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=64)
    ap.add_argument("--qbits", type=int, default=28)
    ap.add_argument("--wbits", type=int, default=26)
    args = ap.parse_args()

    ksk = ev.parse_ksk("inputs/setup/ksk.bin.original")
    A_full, b_full = cancel_samples(ksk)
    A = A_full[: args.samples]
    b = b_full[: args.samples]
    shift = ev.Q_BITS - args.qbits

    print(f"building basis samples={args.samples} n={ev.Lvl0_n} qbits={args.qbits} wbits={args.wbits}", flush=True)
    B, W = build_basis(A, args.qbits, args.wbits)
    print(f"basis_dim={B.nrows}x{B.ncols} starting_LLL", flush=True)
    LLL.reduction(B, delta=0.99)
    print("LLL_done starting_Babai", flush=True)
    target = [int(x >> shift) for x in b] + [W // 2] * ev.Lvl0_n
    M = GSO.Mat(B)
    M.update_gso()
    coeffs = M.babai(target)
    closest = [0] * B.ncols
    for i, ci in enumerate(coeffs):
        if ci:
            for j in range(B.ncols):
                closest[j] += int(ci) * int(B[i, j])
    sec = closest[args.samples : args.samples + ev.Lvl0_n]
    print(f"secret_coord_min={min(sec)} max={max(sec)} sample={sec[:12]}", flush=True)
    bits = []
    for x in closest[args.samples : args.samples + ev.Lvl0_n]:
        # Lattice secret coordinates should be near 0 or W.
        bits.append(1 if abs(int(x) - W) < abs(int(x)) else 0)
    ok, med, p90 = validate_key(bits, A_full, b_full)
    out = "".join(map(str, bits))
    Path("lvl0_lattice_probe_bits.txt").write_text(out + "\n", encoding="ascii")
    print(f"candidate_weight={sum(bits)} heldout_ok={ok}/{len(A_full)} median_abs={med} p90_abs={p90}", flush=True)


if __name__ == "__main__":
    main()
