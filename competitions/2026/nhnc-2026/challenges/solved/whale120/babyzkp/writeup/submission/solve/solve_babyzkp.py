#!/usr/bin/env python3
from __future__ import annotations

import argparse
import random
import re
import secrets
import socket
import sys
import time
from math import ceil

import numpy as np
from numba import njit

ORACLE_LIMIT = 0x1337
E_MIN = 1 << 1022
MASK512 = 1 << 512
V_LEAK = 5
# Minimum number of 1024-bit MT blocks needed when we know 5 low bits from each.
# 19937 effective MT bits + 31 image constraints are enough at this count.
STAGE2_SAMPLES = 3988

# ----------------------------- socket helpers -----------------------------
class Tube:
    def __init__(self, host, port, timeout=20.0):
        self.s = socket.create_connection((host, port), timeout=timeout)
        self.s.settimeout(timeout)
        self.buf = b""

    def close(self):
        try:
            self.s.close()
        except OSError:
            pass

    def recv_until(self, marker: bytes) -> bytes:
        while marker not in self.buf:
            try:
                chunk = self.s.recv(4096)
            except socket.timeout as exc:
                tail = self.buf[-500:]
                raise TimeoutError(f"timeout waiting for {marker!r}; buffered_tail={tail!r}") from exc
            if not chunk:
                raise EOFError(f"connection closed while waiting for {marker!r}")
            self.buf += chunk
            if len(self.buf) > 1_000_000:
                tail = self.buf[-500:]
                raise RuntimeError(f"recv buffer exceeded 1MB waiting for {marker!r}; buffered_tail={tail!r}")
        idx = self.buf.index(marker) + len(marker)
        out, self.buf = self.buf[:idx], self.buf[idx:]
        return out

    def recv_some(self, timeout=2.0) -> bytes:
        old = self.s.gettimeout()
        self.s.settimeout(timeout)
        try:
            while True:
                try:
                    chunk = self.s.recv(4096)
                    if not chunk:
                        break
                    self.buf += chunk
                except socket.timeout:
                    break
            out, self.buf = self.buf, b""
            return out
        finally:
            self.s.settimeout(old)

    def sendline(self, x):
        if isinstance(x, int):
            x = str(x)
        if isinstance(x, str):
            x = x.encode()
        self.s.sendall(x + b"\n")


def last_int(pattern: bytes, data: bytes) -> int:
    vals = re.findall(pattern, data)
    if not vals:
        raise ValueError(f"could not parse {pattern!r} from:\n{data[-500:]!r}")
    return int(vals[-1])


def parse_p(data: bytes) -> int:
    return last_int(rb"p=(\d+)", data)


def parse_a(data: bytes) -> int:
    return last_int(rb"a=(\d+)", data)


def parse_z(data: bytes) -> int:
    return last_int(rb"z=(\d+)", data)


def ceil_div(a, b):
    return -((-a) // b)


def round_div(a, b):
    # nearest integer to a / b, for positive b
    if a >= 0:
        return (a + b // 2) // b
    return -((-a + b // 2) // b)


def do_round(t: Tube, e: int, status: str | None):
    """Assumes the server is currently waiting at e=. Returns z and next prompt if N."""
    t.sendline(e)
    resp = t.recv_until(b"verifier accept? (Y/N)")
    z = parse_z(resp)
    if status is None:
        return z, None
    t.sendline(status)
    if status == "N":
        nxt = t.recv_until(b"e=")
        return z, nxt
    return z, None

# ----------------------------- Stage 1 attack -----------------------------
def random_base(p, D):
    hi = p - 2 - D
    if hi <= E_MIN:
        return None
    return E_MIN + secrets.randbelow(hi - E_MIN + 1)


def query_pair_stage1(t: Tube, p: int, D: int):
    e0 = random_base(p, D)
    if e0 is None:
        raise ValueError("D too large for this stage modulus")
    z0, _ = do_round(t, e0, "N")
    z1, prompt = do_round(t, e0 + D, "N")
    return z1 - z0, prompt


def solve_stage1(t: Tube, first_prompt: bytes, p: int, verbose=False):
    # This stage only needs that w,r are < 2^512.  For two consecutive rounds
    # with challenges e and e+D, z2-z1 = D*w + (r2-r1) unless the hidden pp wraps.
    prompt = first_prompt
    rounds = 0

    # Coarse estimate: D=2^510 gives error < 4 when there is no pp-wrap.
    D0 = 1 << 510
    qs = []
    for _ in range(30):
        d, prompt = query_pair_stage1(t, p, D0)
        rounds += 2
        q = round_div(d, D0)
        if 0 <= q < MASK512:
            qs.append(q)
        if len(qs) >= 9:
            break
    if not qs:
        raise RuntimeError("stage1: failed to get a coarse estimate")
    qs.sort()
    approx = qs[len(qs) // 2]
    if verbose:
        print(f"[stage1] coarse samples={len(qs)} approx_bits={approx.bit_length()}", file=sys.stderr)

    # Choose the largest safe D so D*w + noise < 2^1023 <= pp.  Then each valid
    # pair gives a tiny interval for w.  Work only in a small candidate window
    # around the coarse estimate and ignore intervals that would empty it.
    den = max(1, approx + 16)
    D = ((1 << 1023) - MASK512) // den
    D = min(D, p - 3 - E_MIN)
    if D <= 0:
        raise RuntimeError("stage1: could not choose a safe challenge gap")

    lo = max(0, approx - 64)
    hi = min(MASK512 - 1, approx + 64)
    candidates = set(range(lo, hi + 1))

    for i in range(260):
        d, prompt = query_pair_stage1(t, p, D)
        rounds += 2
        if d < 0:
            continue
        q = d // D
        if abs(q - approx) > 32:
            continue
        L = max(0, ceil_div(d - (MASK512 - 1), D))
        U = min(MASK512 - 1, (d + (MASK512 - 1)) // D)
        new_candidates = {x for x in candidates if L <= x <= U}
        if new_candidates:
            candidates = new_candidates
        if len(candidates) == 1:
            w = next(iter(candidates))
            if verbose:
                print(f"[stage1] solved after {rounds} oracle rounds", file=sys.stderr)
            # Move to an accepting transcript and submit the witness.
            do_round(t, E_MIN, "Y")
            rounds += 1
            t.recv_until(b"w=")
            t.sendline(w)
            return w, rounds

    raise RuntimeError(f"stage1: did not get a unique candidate; left={len(candidates)}")

# ------------------------- MT19937 linear recovery -------------------------
N = 624
M = 397
MATRIX_A = 0x9908B0DF
VARS = 624 * 32
MASK32 = (1 << 32) - 1


def temper_int(y: int) -> int:
    y &= MASK32
    y ^= y >> 11
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= y >> 18
    return y & MASK32


def temper_masks(bits):
    y = bits[:]
    old = y[:]
    for i in range(32):
        y[i] = old[i] ^ (old[i + 11] if i + 11 < 32 else 0)
    old = y[:]
    for i in range(32):
        y[i] = old[i] ^ (old[i - 7] if i >= 7 and ((0x9D2C5680 >> i) & 1) else 0)
    old = y[:]
    for i in range(32):
        y[i] = old[i] ^ (old[i - 15] if i >= 15 and ((0xEFC60000 >> i) & 1) else 0)
    old = y[:]
    for i in range(32):
        y[i] = old[i] ^ (old[i + 18] if i + 18 < 32 else 0)
    return y


def _twist_one(mt, kk, src):
    x = [0] * 32
    for b in range(31):
        x[b] = mt[kk + 1][b]
    x[31] = mt[kk][31]
    xa = [0] * 32
    for b in range(31):
        xa[b] = x[b + 1]
    cond = x[0]
    for b in range(32):
        if (MATRIX_A >> b) & 1:
            xa[b] ^= cond
    return [src[b] ^ xa[b] for b in range(32)]


def twist_state_masks(st):
    # CPython/MT19937 performs the twist in-place.  The second loop refers to
    # already-updated words, and the last word uses already-updated mt[0].
    mt = [w[:] for w in st]
    for kk in range(N - M):
        mt[kk] = _twist_one(mt, kk, mt[kk + M])
    for kk in range(N - M, N - 1):
        mt[kk] = _twist_one(mt, kk, mt[kk + (M - N)])

    x = [0] * 32
    for b in range(31):
        x[b] = mt[0][b]
    x[31] = mt[N - 1][31]
    xa = [0] * 32
    for b in range(31):
        xa[b] = x[b + 1]
    cond = x[0]
    for b in range(32):
        if (MATRIX_A >> b) & 1:
            xa[b] ^= cond
    mt[N - 1] = [mt[M - 1][b] ^ xa[b] for b in range(32)]
    return mt


def equation_masks_for_indices(indices, v):
    st = [[1 << (32 * i + b) for b in range(32)] for i in range(N)]
    idx = 0
    t = 0
    out = []
    it = iter(sorted(indices))
    nxt = next(it, None)
    while nxt is not None:
        if idx >= N:
            st = twist_state_masks(st)
            idx = 0
        y = temper_masks(st[idx])
        if t == nxt:
            out.append(y[:v])
            nxt = next(it, None)
        idx += 1
        t += 1
    return out


def compute_image_constraints():
    # A CPython MT state immediately after a twist lies in a 19937-dimensional
    # image inside the 19968-bit array representation.  These 31 linear
    # constraints recover the bits that future outputs alone do not determine.
    st = [[1 << (32 * i + b) for b in range(32)] for i in range(N)]
    tw = twist_state_masks(st)
    rows = []
    for i in range(N):
        rows.extend(tw[i])

    targets = set(range(31))  # lower 31 bits of state[0]
    basis = [None] * VARS
    combs = [0] * VARS
    for idx, row0 in enumerate(rows):
        if idx in targets:
            continue
        row = row0
        comb = 1 << idx
        while row:
            p = row.bit_length() - 1
            if basis[p] is None:
                basis[p] = row
                combs[p] = comb
                break
            row ^= basis[p]
            comb ^= combs[p]

    constraints = []
    for idx in range(31):
        row = rows[idx]
        comb = 1 << idx
        while row:
            p = row.bit_length() - 1
            row ^= basis[p]
            comb ^= combs[p]
        constraints.append(comb)  # valid current-state bits have dot(comb,state)=0
    return constraints


@njit
def _get_pat(row, b, bc):
    word = b // 64
    off = b % 64
    return (row[word] >> np.uint64(off)) & np.uint64((1 << bc) - 1)


@njit
def _elim_block(mat, ncols, block_size):
    m, W = mat.shape
    pivots = np.empty(ncols, dtype=np.int64)
    r = 0
    table = np.zeros((1 << block_size, W), dtype=np.uint64)
    pivot_pats = np.zeros(block_size, dtype=np.uint64)

    for b in range(0, ncols, block_size):
        bc = block_size
        if b + bc > ncols:
            bc = ncols - b
        start_r = r
        num = 0

        for jj in range(bc):
            found = -1
            for i in range(r, m):
                tmp = _get_pat(mat[i], b, bc)
                for h in range(num):
                    if ((tmp >> np.uint64(h)) & np.uint64(1)) != 0:
                        tmp ^= pivot_pats[h]
                if ((tmp >> np.uint64(jj)) & np.uint64(1)) != 0:
                    found = i
                    break
            if found == -1:
                continue

            if found != r:
                for col in range(W):
                    tv = mat[r, col]
                    mat[r, col] = mat[found, col]
                    mat[found, col] = tv

            tmp = _get_pat(mat[r], b, bc)
            for h in range(num):
                if ((tmp >> np.uint64(h)) & np.uint64(1)) != 0:
                    for col in range(W):
                        mat[r, col] ^= mat[start_r + h, col]
                    tmp ^= pivot_pats[h]

            pivot_pats[num] = _get_pat(mat[r], b, bc)
            pivots[r] = b + jj
            r += 1
            num += 1
            if r == m:
                break

        maxpat = 1 << bc
        for pat in range(maxpat):
            for col in range(W):
                table[pat, col] = np.uint64(0)
            tmp = np.uint64(pat)
            for h in range(num):
                if ((tmp >> np.uint64(h)) & np.uint64(1)) != 0:
                    for col in range(W):
                        table[pat, col] ^= mat[start_r + h, col]
                    tmp ^= pivot_pats[h]

        for i in range(r, m):
            pat = _get_pat(mat[i], b, bc)
            if pat != np.uint64(0):
                for col in range(W):
                    mat[i, col] ^= table[pat, col]
        if r == m:
            break
    return pivots[:r]


def warm_numba():
    W = (VARS + 1 + 63) // 64
    dummy = np.zeros((1, W), dtype=np.uint64)
    _elim_block(dummy, VARS, 8)


def bit_parity(x: int) -> int:
    if hasattr(int, "bit_count"):
        return x.bit_count() & 1
    return bin(x).count("1") & 1


def solve_mt_from_lowbits(residues, v=V_LEAK):
    indices = [32 * (i + 1) for i in range(len(residues))]
    masks_list = equation_masks_for_indices(indices, v)
    constraints = compute_image_constraints()
    W = (VARS + 1 + 63) // 64
    mat = np.empty((len(residues) * v + len(constraints), W), dtype=np.uint64)

    r = 0
    for res, masks in zip(residues, masks_list):
        for b, mask in enumerate(masks):
            row = mask | (((res >> b) & 1) << VARS)
            mat[r] = np.frombuffer(row.to_bytes(W * 8, "little"), dtype=np.uint64)
            r += 1
    for c in constraints:
        mat[r] = np.frombuffer(c.to_bytes(W * 8, "little"), dtype=np.uint64)
        r += 1

    pivots = _elim_block(mat, VARS, 8)
    if len(pivots) < VARS:
        raise RuntimeError(f"MT linear system rank too small: {len(pivots)}")

    rows = [int.from_bytes(mat[i].tobytes(), "little") for i in range(VARS)]
    sol = 0
    varmask = (1 << VARS) - 1
    for i in range(VARS - 1, -1, -1):
        c = int(pivots[i])
        row = rows[i]
        rhs = (row >> VARS) & 1
        higher = row & varmask & ~((1 << (c + 1)) - 1)
        if bit_parity(higher & sol) ^ rhs:
            sol |= 1 << c

    w = 0
    for i in range(32):
        state_word = 0
        for b in range(32):
            if (sol >> (32 * i + b)) & 1:
                state_word |= 1 << b
        w |= temper_int(state_word) << (32 * i)
    return w

# ----------------------- low bits from the Schnorr a -----------------------
def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def two_adic_order_exp_of_2(p: int) -> int:
    s = v2(p - 1)
    odd = (p - 1) >> s
    h = pow(2, odd, p)
    t = 0
    cur = h
    while cur != 1:
        t += 1
        cur = pow(cur, 2, p)
        if t > s:
            raise RuntimeError("unexpected order computation failure")
    return t


def lowbit_table(p: int, t: int, v: int):
    s = v2(p - 1)
    odd = (p - 1) >> s
    h = pow(2, odd, p)              # order 2^t
    hv = pow(h, 1 << (t - v), p)    # order 2^v
    table = {pow(hv, x, p): x for x in range(1 << v)}
    exp = odd * (1 << (t - v))
    return table, exp

# ----------------------------- Stage 2 attack -----------------------------
def solve_stage2(tube: Tube, first_prompt: bytes, p: int, oracle_count: int, verbose=False):
    texp = two_adic_order_exp_of_2(p)
    if verbose:
        print(f"[stage2] v2(ord_p(2))={texp}", file=sys.stderr)
    if texp < V_LEAK:
        raise RuntimeError("stage2 p does not leak enough low bits; reconnect")

    if oracle_count + STAGE2_SAMPLES > ORACLE_LIMIT:
        raise RuntimeError("not enough oracle budget left for stage2")

    table, exp = lowbit_table(p, texp, V_LEAK)
    residues = []
    prompt = first_prompt
    e = E_MIN

    for i in range(STAGE2_SAMPLES):
        if verbose and i % 128 == 0:
            print(f"[stage2] sample {i}/{STAGE2_SAMPLES}", file=sys.stderr, flush=True)
        a = parse_a(prompt)
        av = pow(a, exp, p)
        residues.append(table[av])
        tube.sendline(e)
        tube.recv_until(b"verifier accept? (Y/N)")
        if i + 1 < STAGE2_SAMPLES:
            tube.sendline("N")
            prompt = tube.recv_until(b"e=")
        elif verbose:
            print(f"[stage2] collected {len(residues)} low-bit samples", file=sys.stderr, flush=True)

    start = time.time()
    if verbose:
        print("[stage2] starting MT linear solve", file=sys.stderr, flush=True)
    w = solve_mt_from_lowbits(residues, V_LEAK)
    if verbose:
        print(f"[stage2] MT solve took {time.time() - start:.2f}s", file=sys.stderr, flush=True)

    tube.sendline("Y")
    tube.recv_until(b"w=")
    tube.sendline(w)
    return w

# ----------------------------------- main ----------------------------------
def attempt(host, port, verbose=False):
    tube = Tube(host, port)
    try:
        prompt = tube.recv_until(b"e=")
        p1 = parse_p(prompt)
        if verbose:
            print(f"[+] connected; stage1 p bits={p1.bit_length()}", file=sys.stderr)
        w1, used = solve_stage1(tube, prompt, p1, verbose=verbose)
        if verbose:
            print(f"[+] stage1 w={w1}", file=sys.stderr)

        prompt = tube.recv_until(b"e=")
        p2 = parse_p(prompt)
        if verbose:
            print(f"[+] stage2 p bits={p2.bit_length()}, oracle used={used}", file=sys.stderr)
        w2 = solve_stage2(tube, prompt, p2, used, verbose=verbose)
        if verbose:
            print(f"[+] stage2 w={w2}", file=sys.stderr)

        out = tube.recv_some(timeout=3.0)
        return out.decode(errors="replace")
    finally:
        tube.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host", nargs="?", default="chal.whale-tw.com")
    ap.add_argument("port", nargs="?", default=51337, type=int)
    ap.add_argument("--max-attempts", type=int, default=200)
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    # Compile numba before opening a network connection.
    warm_numba()

    for attempt_no in range(1, args.max_attempts + 1):
        try:
            if args.verbose:
                print(f"[*] attempt {attempt_no}", file=sys.stderr)
            result = attempt(args.host, args.port, verbose=args.verbose)
            print(result)
            if result:
                return
        except Exception as exc:
            if args.verbose:
                print(f"[-] attempt {attempt_no} failed: {exc}", file=sys.stderr)
            continue
    raise SystemExit("no successful attempt; increase --max-attempts")


if __name__ == "__main__":
    main()
