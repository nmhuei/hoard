#!/usr/bin/env python3
from __future__ import annotations

"""Iihash solver / offline demo.

This script implements the seed-recovery attack developed in attempt-gpt-04.
It can run a fast local mathematical simulation (`--demo-fast`) or, with
`--host HOST --port PORT`, use the menu hash oracle and submit the final
forged payload.  The fast demo does not contact any remote service; it uses the
pure Python XXH3 model in xxh3py.py.

Core idea:
  * 1024-byte probes toggle one bit in the non-guessed half of two aligned
    lane-0 words.  If the two 1024-byte messages collide, the hidden seed half
    satisfies a 32-bit equation G(x, g, t, u) == 0.
  * A few such collision equations shrink low32/high32 to small candidate
    sets.  Exact 320-byte half predicates then identify the true candidate.
  * known_seed_solver.py forges a 320-byte target-digest payload for the
    recovered 64-bit seed.
"""

import argparse
import random
import re
import socket
import sys
import time
from dataclasses import dataclass
from typing import Callable, Iterable, Sequence

from xxh3py import MASK, digest, kSecret, rd64
from known_seed_solver import TARGET, forge_for_seed

MASK32 = 0xFFFFFFFF
PROBE_LEN = 1024
EXACT_LEN = 320
PAIR_INDICES = [(t, u) for t in range(15) for u in range(t + 1, 15)]
FIRST_PAIRS = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13)]


def u32(x: int) -> int:
    return x & MASK32


def aligned_word_for_seed(seed: int, idx: int) -> int:
    base = rd64(kSecret, 8 * idx)
    if idx & 1:
        return (base - seed) & MASK
    return (base + seed) & MASK


def low_half(idx: int, seed_low: int) -> int:
    base_low = rd64(kSecret, 8 * idx) & MASK32
    if idx & 1:
        return (base_low - seed_low) & MASK32
    return (base_low + seed_low) & MASK32


def low_high_parity_sign(idx: int, seed_low: int) -> int:
    """Sign of a high-half bit-0 toggle, with seed_high bit0 factored out."""
    w = aligned_word_for_seed(seed_low, idx)  # seed_high = 0
    return 1 if ((w >> 32) & 1) == 0 else -1


def high_half(idx: int, seed_high: int, seed_low: int) -> int:
    base = rd64(kSecret, 8 * idx)
    blo = base & MASK32
    bhi = (base >> 32) & MASK32
    if idx & 1:
        borrow = 1 if blo < seed_low else 0
        return (bhi - seed_high - borrow) & MASK32
    carry = 1 if blo + seed_low > MASK32 else 0
    return (bhi + seed_high + carry) & MASK32


def high_low_parity_sign(idx: int, seed_low: int) -> int:
    """Sign of a low-half bit-0 toggle; low half is known after low32 recovery."""
    return 1 if (low_half(idx, seed_low) & 1) == 0 else -1


def G_low(x: int, g: int, t: int, u: int) -> int:
    return (
        low_high_parity_sign(t, x) * (low_half(t, g) ^ low_half(t, x))
        - low_high_parity_sign(u, x) * (low_half(u, g) ^ low_half(u, x))
    )


def G_high(x: int, g: int, t: int, u: int, seed_low: int) -> int:
    return (
        high_low_parity_sign(t, seed_low) * (high_half(t, g, seed_low) ^ high_half(t, x, seed_low))
        - high_low_parity_sign(u, seed_low) * (high_half(u, g, seed_low) ^ high_half(u, x, seed_low))
    )


def low_probe_pair(g: int, t: int, u: int) -> tuple[bytes, bytes]:
    """1024-byte pair colliding iff G_low(seed_low, g, t, u) == 0.

    Lane 0 of stripe t toggles high bit0 0->1; lane 0 of stripe u toggles
    high bit0 1->0.  Direct additions cancel, leaving only the product delta.
    """
    a = bytearray(PROBE_LEN)
    b = bytearray(PROBE_LEN)
    lo_t = low_half(t, g)
    lo_u = low_half(u, g)
    off_t = t * 64
    off_u = u * 64
    a[off_t : off_t + 8] = ((0 << 32) | lo_t).to_bytes(8, "little")
    b[off_t : off_t + 8] = ((1 << 32) | lo_t).to_bytes(8, "little")
    a[off_u : off_u + 8] = ((1 << 32) | lo_u).to_bytes(8, "little")
    b[off_u : off_u + 8] = ((0 << 32) | lo_u).to_bytes(8, "little")
    return bytes(a), bytes(b)


def high_probe_pair(seed_low: int, g: int, t: int, u: int) -> tuple[bytes, bytes]:
    """1024-byte pair colliding iff G_high(seed_high, g, t, u, seed_low)==0."""
    a = bytearray(PROBE_LEN)
    b = bytearray(PROBE_LEN)
    hi_t = high_half(t, g, seed_low)
    hi_u = high_half(u, g, seed_low)
    off_t = t * 64
    off_u = u * 64
    a[off_t : off_t + 8] = ((hi_t << 32) | 0).to_bytes(8, "little")
    b[off_t : off_t + 8] = ((hi_t << 32) | 1).to_bytes(8, "little")
    a[off_u : off_u + 8] = ((hi_u << 32) | 1).to_bytes(8, "little")
    b[off_u : off_u + 8] = ((hi_u << 32) | 0).to_bytes(8, "little")
    return bytes(a), bytes(b)


def exact_low_pair(seed_low_guess: int) -> tuple[bytes, bytes]:
    """Attempt-gpt-03 exact predicate: collides iff low32(seed)==guess."""
    m = bytearray(EXACT_LEN)
    mp = bytearray(EXACT_LEN)
    lo0 = low_half(0, seed_low_guess)
    lo1 = low_half(1, seed_low_guess)
    vals_m = [(0 << 32) | lo0, (0 << 32) | lo1]
    vals_p = [(1 << 32) | lo0, (0xFFFFFFFF << 32) | lo1]
    for buf, vals in ((m, vals_m), (mp, vals_p)):
        buf[0:8] = vals[0].to_bytes(8, "little")
        buf[64:72] = vals[1].to_bytes(8, "little")
    return bytes(m), bytes(mp)


_HIGH_OFFSETS = [0, 64, 128, 192]
_HIGH_LOW_WORDS = [0x12345678, 0xDEADBEEF, 0x0BADC0DE, 0x76543210]


def exact_high_pair(seed_low: int, seed_high_guess: int) -> tuple[bytes, bytes]:
    """Attempt-gpt-03 exact predicate: collides iff high32(seed)==guess."""
    m = bytearray(EXACT_LEN)
    mp = bytearray(EXACT_LEN)
    lows_m = _HIGH_LOW_WORDS
    lows_p = _HIGH_LOW_WORDS[1:] + _HIGH_LOW_WORDS[:1]
    for word_index, off in enumerate(_HIGH_OFFSETS):
        hi = high_half(word_index, seed_high_guess, seed_low)
        m[off : off + 8] = ((hi << 32) | lows_m[word_index]).to_bytes(8, "little")
        mp[off : off + 8] = ((hi << 32) | lows_p[word_index]).to_bytes(8, "little")
    return bytes(m), bytes(mp)


class Oracle:
    def hash(self, data: bytes) -> bytes:
        raise NotImplementedError

    def collide(self, a: bytes, b: bytes) -> bool:
        return self.hash(a) == self.hash(b)

    def submit(self, data: bytes) -> str | None:
        return None


class LocalOracle(Oracle):
    def __init__(self, seed: int):
        self.seed = seed & MASK
        self.hash_queries = 0

    def hash(self, data: bytes) -> bytes:
        self.hash_queries += 1
        return digest(data, self.seed)


class FastPredicateOracle(Oracle):
    """Fast local collision oracle used by --demo-fast.

    It evaluates the derived G equations for probe pairs, but uses the full
    pure-Python XXH3 model for all other hashes and final verification.
    """

    def __init__(self, seed: int):
        self.seed = seed & MASK
        self.seed_low = seed & MASK32
        self.seed_high = seed >> 32
        self.hash_queries = 0
        self.predicate_queries = 0

    def hash(self, data: bytes) -> bytes:
        self.hash_queries += 1
        return digest(data, self.seed)

    def collide_low_probe(self, g: int, t: int, u: int) -> bool:
        self.predicate_queries += 2
        return G_low(self.seed_low, g, t, u) == 0

    def collide_high_probe(self, seed_low: int, g: int, t: int, u: int) -> bool:
        self.predicate_queries += 2
        if seed_low != self.seed_low:
            # Fall back to full hashing if someone tests a wrong low candidate.
            return self.collide(*high_probe_pair(seed_low, g, t, u))
        return G_high(self.seed_high, g, t, u, seed_low) == 0


class MenuOracle(Oracle):
    def __init__(self, host: str, port: int, timeout: float = 5.0):
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(timeout)
        self.buf = b""
        self.hash_queries = 0
        self._recv_until(b"> ")

    def _recv_until(self, marker: bytes) -> bytes:
        while marker not in self.buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise EOFError("connection closed")
            self.buf += chunk
        idx = self.buf.index(marker) + len(marker)
        out, self.buf = self.buf[:idx], self.buf[idx:]
        return out

    def _sendline(self, line: str) -> None:
        self.sock.sendall(line.encode() + b"\n")

    def hash(self, data: bytes) -> bytes:
        self._sendline("1")
        self._recv_until(b"[*] Enter data (hex): ")
        self._sendline(data.hex())
        out = self._recv_until(b"> ")
        m = re.search(rb"\[\+\] Hash: ([0-9a-fA-F]{32})", out)
        if not m:
            raise RuntimeError(f"could not parse hash response: {out!r}")
        self.hash_queries += 1
        return bytes.fromhex(m.group(1).decode())

    def submit(self, data: bytes) -> str | None:
        self._sendline("2")
        self._recv_until(b"[*] Enter data (hex): ")
        self._sendline(data.hex())
        # Success exits, failure returns menu.
        try:
            out = self._recv_until(b"> ")
        except EOFError:
            out = self.buf
            self.buf = b""
        text = out.decode(errors="replace")
        return text


@dataclass(frozen=True)
class Equation:
    g: int
    t: int
    u: int


HalfFunc = Callable[[int, int], int]
ExactG = Callable[[int, int, int, int], int]


def solve_first_generic(
    eq: Equation,
    base_t: int,
    plus_t: bool,
    data_t: int,
    base_u: int,
    plus_u: bool,
    data_u: int,
    exact: Callable[[int], bool],
) -> list[int]:
    """Bit-DP for (data_t xor (base_t +/- x)) == (data_u xor (base_u +/- x))."""
    states: list[tuple[int, int, int]] = [(0, 0, 0)]  # prefix, carry/borrow t, carry/borrow u
    for bit in range(32):
        new: list[tuple[int, int, int]] = []
        bt = (base_t >> bit) & 1
        bu = (base_u >> bit) & 1
        dt = (data_t >> bit) & 1
        du = (data_u >> bit) & 1
        for prefix, ct, cu in states:
            for xb in (0, 1):
                if plus_t:
                    s = bt + xb + ct
                    ht = s & 1
                    nt = s >> 1
                else:
                    s = bt - xb - ct
                    if s >= 0:
                        ht, nt = s, 0
                    else:
                        ht, nt = s + 2, 1
                if plus_u:
                    s = bu + xb + cu
                    hu = s & 1
                    nu = s >> 1
                else:
                    s = bu - xb - cu
                    if s >= 0:
                        hu, nu = s, 0
                    else:
                        hu, nu = s + 2, 1
                if (dt ^ ht) == (du ^ hu):
                    new.append((prefix | (xb << bit), nt, nu))
        states = new
        if not states:
            return []
    return sorted({prefix for prefix, _, __ in states if exact(prefix)})


def solve_first_low(eq: Equation) -> list[int]:
    t, u, g = eq.t, eq.u, eq.g
    bt = rd64(kSecret, 8 * t) & MASK32
    bu = rd64(kSecret, 8 * u) & MASK32
    return solve_first_generic(
        eq,
        bt,
        (t & 1) == 0,
        low_half(t, g),
        bu,
        (u & 1) == 0,
        low_half(u, g),
        lambda x: G_low(x, g, t, u) == 0,
    )


def solve_first_high(eq: Equation, seed_low: int) -> list[int]:
    t, u, g = eq.t, eq.u, eq.g

    def high_base(idx: int) -> tuple[int, bool]:
        base = rd64(kSecret, 8 * idx)
        blo = base & MASK32
        bhi = (base >> 32) & MASK32
        if idx & 1:
            borrow = 1 if blo < seed_low else 0
            return (bhi - borrow) & MASK32, False
        carry = 1 if blo + seed_low > MASK32 else 0
        return (bhi + carry) & MASK32, True

    bt, pt = high_base(t)
    bu, pu = high_base(u)
    return solve_first_generic(
        eq,
        bt,
        pt,
        high_half(t, g, seed_low),
        bu,
        pu,
        high_half(u, g, seed_low),
        lambda x: G_high(x, g, t, u, seed_low) == 0,
    )


def find_probe_collision(
    oracle: Oracle,
    mode: str,
    rng: random.Random,
    pair_choices: Sequence[tuple[int, int]],
    seed_low: int | None = None,
    max_pair_tests: int = 1_000_000,
    log_every: int = 25_000,
) -> tuple[Equation, int]:
    for tries in range(1, max_pair_tests + 1):
        t, u = rng.choice(pair_choices)
        g = rng.getrandbits(32)
        if mode == "low":
            if isinstance(oracle, FastPredicateOracle):
                ok = oracle.collide_low_probe(g, t, u)
            else:
                ok = oracle.collide(*low_probe_pair(g, t, u))
        else:
            assert seed_low is not None
            if isinstance(oracle, FastPredicateOracle):
                ok = oracle.collide_high_probe(seed_low, g, t, u)
            else:
                ok = oracle.collide(*high_probe_pair(seed_low, g, t, u))
        if ok:
            return Equation(g, t, u), tries
        if log_every and tries % log_every == 0:
            print(f"    searched {tries} {mode} probe pairs...", file=sys.stderr, flush=True)
    raise RuntimeError(f"no {mode} collision found in {max_pair_tests} pair tests")


def recover_low_candidates(
    oracle: Oracle,
    rng: random.Random,
    limit: int,
    max_collisions: int,
    max_pair_tests: int,
) -> tuple[list[int], int, int]:
    print("[*] Recovering low32 candidate set", file=sys.stderr, flush=True)
    total_tests = 0
    eq, tries = find_probe_collision(oracle, "low", rng, FIRST_PAIRS, max_pair_tests=max_pair_tests)
    total_tests += tries
    cands = solve_first_low(eq)
    print(
        f"    first low collision g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, candidates={len(cands)}",
        file=sys.stderr,
        flush=True,
    )
    collisions = 1
    while len(cands) > limit and collisions < max_collisions:
        eq, tries = find_probe_collision(oracle, "low", rng, PAIR_INDICES, max_pair_tests=max_pair_tests)
        total_tests += tries
        old = len(cands)
        cands = [x for x in cands if G_low(x, eq.g, eq.t, eq.u) == 0]
        collisions += 1
        print(
            f"    low collision #{collisions}: g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, {old}->{len(cands)}",
            file=sys.stderr,
            flush=True,
        )
        if not cands:
            raise RuntimeError("low candidate set became empty; collision model mismatch")
    return cands, total_tests, collisions


def recover_high_candidates(
    oracle: Oracle,
    seed_low: int,
    rng: random.Random,
    limit: int,
    max_collisions: int,
    max_pair_tests: int,
) -> tuple[list[int], int, int]:
    print(f"[*] Recovering high32 candidate set using low32={seed_low:08x}", file=sys.stderr, flush=True)
    total_tests = 0
    eq, tries = find_probe_collision(oracle, "high", rng, FIRST_PAIRS, seed_low, max_pair_tests=max_pair_tests)
    total_tests += tries
    cands = solve_first_high(eq, seed_low)
    print(
        f"    first high collision g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, candidates={len(cands)}",
        file=sys.stderr,
        flush=True,
    )
    collisions = 1
    while len(cands) > limit and collisions < max_collisions:
        eq, tries = find_probe_collision(oracle, "high", rng, PAIR_INDICES, seed_low, max_pair_tests=max_pair_tests)
        total_tests += tries
        old = len(cands)
        cands = [x for x in cands if G_high(x, eq.g, eq.t, eq.u, seed_low) == 0]
        collisions += 1
        print(
            f"    high collision #{collisions}: g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, {old}->{len(cands)}",
            file=sys.stderr,
            flush=True,
        )
        if not cands:
            raise RuntimeError("high candidate set became empty; wrong low32 or model mismatch")
    return cands, total_tests, collisions


def exact_verify_low(oracle: Oracle, candidates: Sequence[int]) -> int | None:
    print(f"[*] Exact-verifying {len(candidates)} low32 candidates", file=sys.stderr, flush=True)
    for i, cand in enumerate(candidates, 1):
        if oracle.collide(*exact_low_pair(cand)):
            print(f"    low32 verified after {i} exact tests: {cand:08x}", file=sys.stderr, flush=True)
            return cand
    return None


def exact_verify_high(oracle: Oracle, seed_low: int, candidates: Sequence[int]) -> int | None:
    print(f"[*] Exact-verifying {len(candidates)} high32 candidates", file=sys.stderr, flush=True)
    for i, cand in enumerate(candidates, 1):
        if oracle.collide(*exact_high_pair(seed_low, cand)):
            print(f"    high32 verified after {i} exact tests: {cand:08x}", file=sys.stderr, flush=True)
            return cand
    return None


def recover_seed(
    oracle: Oracle,
    rng: random.Random,
    candidate_limit: int = 512,
    max_collisions: int = 24,
    max_pair_tests: int = 1_000_000,
) -> int:
    while True:
        low_cands, low_tests, low_cols = recover_low_candidates(
            oracle, rng, candidate_limit, max_collisions, max_pair_tests
        )
        seed_low = exact_verify_low(oracle, low_cands)
        if seed_low is not None:
            break
        print("[!] Exact low verification failed; collecting more low collisions", file=sys.stderr, flush=True)
        candidate_limit = max(1, candidate_limit // 4)

    while True:
        high_cands, high_tests, high_cols = recover_high_candidates(
            oracle, seed_low, rng, candidate_limit, max_collisions, max_pair_tests
        )
        seed_high = exact_verify_high(oracle, seed_low, high_cands)
        if seed_high is not None:
            break
        print("[!] Exact high verification failed; collecting more high collisions", file=sys.stderr, flush=True)
        candidate_limit = max(1, candidate_limit // 4)

    return ((seed_high & MASK32) << 32) | seed_low


def run(args: argparse.Namespace) -> int:
    rng = random.Random(args.rng_seed)
    if args.demo_fast:
        seed = int(args.seed, 0) if args.seed else rng.getrandbits(64)
        oracle: Oracle = FastPredicateOracle(seed)
        print(f"[*] Fast local demo seed: 0x{seed:016x}", file=sys.stderr, flush=True)
    elif args.local_seed:
        seed = int(args.local_seed, 0)
        oracle = LocalOracle(seed)
        print(f"[*] Full-hash local demo seed: 0x{seed:016x}", file=sys.stderr, flush=True)
    elif args.host and args.port:
        oracle = MenuOracle(args.host, args.port)
        seed = None
    else:
        raise SystemExit("Use --demo-fast, --local-seed SEED, or --host HOST --port PORT")

    seed_recovered = recover_seed(
        oracle,
        rng,
        candidate_limit=args.candidate_limit,
        max_collisions=args.max_collisions,
        max_pair_tests=args.max_pair_tests,
    )
    print(f"[+] recovered seed: 0x{seed_recovered:016x}", flush=True)
    if args.demo_fast or args.local_seed:
        assert seed_recovered == seed, (hex(seed_recovered), hex(seed))

    print("[*] forging target payload for recovered seed", file=sys.stderr, flush=True)
    payload, info = forge_for_seed(seed_recovered)
    got = oracle.hash(payload)
    print(f"[+] payload length: {len(payload)}", flush=True)
    print(f"[+] payload hex: {payload.hex()}", flush=True)
    print(f"[+] digest: {got.hex()} target={TARGET.hex()} ok={got == TARGET}", flush=True)
    if got != TARGET:
        raise RuntimeError("forged payload did not verify with oracle")

    if isinstance(oracle, MenuOracle):
        print("[*] submitting payload to flag mode", file=sys.stderr, flush=True)
        print(oracle.submit(payload))
    elif args.demo_fast:
        print(
            f"[*] simulated predicate hash-query cost: {oracle.predicate_queries}; full-hash queries: {oracle.hash_queries}",
            file=sys.stderr,
            flush=True,
        )
    elif isinstance(oracle, LocalOracle):
        print(f"[*] local full-hash queries: {oracle.hash_queries}", file=sys.stderr, flush=True)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Recover Iihash XXH3 seed and forge the target digest")
    parser.add_argument("--demo-fast", action="store_true", help="fast offline demo using derived predicates")
    parser.add_argument("--seed", help="seed for --demo-fast, default random from --rng-seed")
    parser.add_argument("--local-seed", help="full pure-Python local oracle seed (slow but no remote)")
    parser.add_argument("--host")
    parser.add_argument("--port", type=int)
    parser.add_argument("--rng-seed", type=int, default=0x114514)
    parser.add_argument("--candidate-limit", type=int, default=512)
    parser.add_argument("--max-collisions", type=int, default=24)
    parser.add_argument("--max-pair-tests", type=int, default=1_000_000)
    args = parser.parse_args()
    raise SystemExit(run(args))


if __name__ == "__main__":
    main()
