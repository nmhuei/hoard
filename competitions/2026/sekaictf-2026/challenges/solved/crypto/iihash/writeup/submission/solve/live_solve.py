#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import re
import shlex
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Sequence


ATTEMPT_DIR = Path(__file__).resolve().parent
GPT4_DIR = ATTEMPT_DIR.parent / "attempt-gpt-04"
sys.path.insert(0, str(GPT4_DIR))

from solve import (  # type: ignore  # noqa: E402
    Equation,
    FIRST_PAIRS,
    PAIR_INDICES,
    TARGET,
    G_high,
    G_low,
    exact_high_pair,
    exact_low_pair,
    forge_for_seed,
    high_probe_pair,
    low_probe_pair,
    recover_seed,
    solve_first_high,
    solve_first_low,
)


FLAG_RE = re.compile(r"SEKAI\{[^}\r\n]+\}")


class PowBatchMenuOracle:
    def __init__(self, host: str, port: int, timeout: float, batch_size: int):
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(timeout)
        self.buf = b""
        self.hash_queries = 0
        self.batch_size = batch_size
        self._handle_pow()

    def _recv_until(self, marker: bytes) -> bytes:
        while marker not in self.buf:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("connection closed")
            self.buf += chunk
        idx = self.buf.index(marker) + len(marker)
        out, self.buf = self.buf[:idx], self.buf[idx:]
        return out

    def _sendline(self, line: str) -> None:
        self.sock.sendall(line.encode() + b"\n")

    def _handle_pow(self) -> None:
        banner = self._recv_until(b"solution:")
        m = re.search(rb"sh -s ([^\s]+)", banner)
        if not m:
            raise RuntimeError(f"could not parse PoW challenge: {banner!r}")
        challenge = m.group(1).decode()
        env = os.environ.copy()
        env["XDG_CACHE_HOME"] = "/tmp/redpwnpow-cache"
        cmd = f"curl -sSfL https://pwn.red/pow | sh -s {shlex.quote(challenge)}"
        print(f"[*] solving PoW {challenge}", file=sys.stderr, flush=True)
        sol = subprocess.check_output(["/bin/sh", "-c", cmd], env=env, timeout=180).strip().decode()
        if "\n" in sol:
            sol = sol.splitlines()[-1].strip()
        self._sendline(sol)
        out = self._recv_until(b"> ")
        if b"incorrect" in out.lower():
            raise RuntimeError(f"PoW rejected: {out!r}")
        print("[+] PoW accepted; menu reached", file=sys.stderr, flush=True)

    def hash_many(self, datas: Sequence[bytes]) -> list[bytes]:
        out: list[bytes] = []
        for start in range(0, len(datas), self.batch_size):
            chunk = datas[start : start + self.batch_size]
            for data in chunk:
                self._sendline("1")
                self._sendline(data.hex())
            for _ in chunk:
                frame = self._recv_until(b"> ")
                m = re.search(rb"\[\+\] Hash: ([0-9a-fA-F]{32})", frame)
                if not m:
                    raise RuntimeError(f"could not parse hash frame: {frame[:500]!r}")
                out.append(bytes.fromhex(m.group(1).decode()))
            self.hash_queries += len(chunk)
        return out

    def hash(self, data: bytes) -> bytes:
        return self.hash_many([data])[0]

    def collide_pairs(self, pairs: Sequence[tuple[bytes, bytes]]) -> list[bool]:
        datas: list[bytes] = []
        for a, b in pairs:
            datas.append(a)
            datas.append(b)
        hashes = self.hash_many(datas)
        return [hashes[i] == hashes[i + 1] for i in range(0, len(hashes), 2)]

    def collide(self, a: bytes, b: bytes) -> bool:
        return self.collide_pairs([(a, b)])[0]

    def submit(self, data: bytes) -> str:
        self._sendline("2")
        self._sendline(data.hex())
        chunks = []
        deadline = time.time() + 5.0
        while time.time() < deadline:
            try:
                chunk = self.sock.recv(65536)
            except socket.timeout:
                break
            if not chunk:
                break
            chunks.append(chunk)
            if b"SEKAI{" in chunk or b"Verification failed" in chunk:
                time.sleep(0.2)
                try:
                    more = self.sock.recv(65536)
                    if more:
                        chunks.append(more)
                except Exception:
                    pass
                break
        return b"".join(chunks).decode(errors="replace")


def find_probe_collision_batched(
    oracle: PowBatchMenuOracle,
    mode: str,
    rng,
    pair_choices: Sequence[tuple[int, int]],
    seed_low: int | None = None,
    max_pair_tests: int = 1_000_000,
    log_every: int = 25_000,
    batch_pairs: int = 128,
) -> tuple[Equation, int]:
    tried = 0
    while tried < max_pair_tests:
        n = min(batch_pairs, max_pair_tests - tried)
        specs: list[tuple[int, int, int]] = []
        payload_pairs: list[tuple[bytes, bytes]] = []
        for _ in range(n):
            t, u = rng.choice(pair_choices)
            g = rng.getrandbits(32)
            specs.append((g, t, u))
            if mode == "low":
                payload_pairs.append(low_probe_pair(g, t, u))
            else:
                assert seed_low is not None
                payload_pairs.append(high_probe_pair(seed_low, g, t, u))
        results = oracle.collide_pairs(payload_pairs)
        for i, ok in enumerate(results):
            if ok:
                g, t, u = specs[i]
                return Equation(g, t, u), tried + i + 1
        tried += n
        if log_every and tried % log_every < batch_pairs:
            print(
                f"    searched {tried} {mode} probe pairs; hash_queries={oracle.hash_queries}",
                file=sys.stderr,
                flush=True,
            )
    raise RuntimeError(f"no {mode} collision found in {max_pair_tests} pair tests")


def exact_verify_low_batched(oracle: PowBatchMenuOracle, candidates: Sequence[int], batch_pairs: int) -> int | None:
    print(f"[*] Exact-verifying {len(candidates)} low32 candidates", file=sys.stderr, flush=True)
    for start in range(0, len(candidates), batch_pairs):
        chunk = candidates[start : start + batch_pairs]
        results = oracle.collide_pairs([exact_low_pair(c) for c in chunk])
        for off, ok in enumerate(results):
            if ok:
                cand = chunk[off]
                print(f"    low32 verified after {start + off + 1} exact tests: {cand:08x}", file=sys.stderr, flush=True)
                return cand
    return None


def exact_verify_high_batched(
    oracle: PowBatchMenuOracle, seed_low: int, candidates: Sequence[int], batch_pairs: int
) -> int | None:
    print(f"[*] Exact-verifying {len(candidates)} high32 candidates", file=sys.stderr, flush=True)
    for start in range(0, len(candidates), batch_pairs):
        chunk = candidates[start : start + batch_pairs]
        results = oracle.collide_pairs([exact_high_pair(seed_low, c) for c in chunk])
        for off, ok in enumerate(results):
            if ok:
                cand = chunk[off]
                print(f"    high32 verified after {start + off + 1} exact tests: {cand:08x}", file=sys.stderr, flush=True)
                return cand
    return None


def recover_seed_batched(
    oracle: PowBatchMenuOracle,
    rng,
    candidate_limit: int,
    max_collisions: int,
    max_pair_tests: int,
    batch_pairs: int,
) -> int:
    while True:
        print("[*] Recovering low32 candidate set", file=sys.stderr, flush=True)
        # Use all lane-0 pair choices for the first live equation. The adjacent
        # subset is fine in many seeds but can have a poor collision rate.
        eq, tries = find_probe_collision_batched(
            oracle, "low", rng, PAIR_INDICES, max_pair_tests=max_pair_tests, batch_pairs=batch_pairs
        )
        cands = solve_first_low(eq)
        print(
            f"    first low collision g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, candidates={len(cands)}",
            file=sys.stderr,
            flush=True,
        )
        collisions = 1
        while len(cands) > candidate_limit and collisions < max_collisions:
            eq, tries = find_probe_collision_batched(
                oracle, "low", rng, PAIR_INDICES, max_pair_tests=max_pair_tests, batch_pairs=batch_pairs
            )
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
        seed_low = exact_verify_low_batched(oracle, cands, batch_pairs)
        if seed_low is not None:
            break
        print("[!] Exact low verification failed; shrinking and retrying", file=sys.stderr, flush=True)
        candidate_limit = max(1, candidate_limit // 4)

    while True:
        print(f"[*] Recovering high32 candidate set using low32={seed_low:08x}", file=sys.stderr, flush=True)
        # Some seed_low values make the small adjacent-pair subset almost never
        # collide for high32. Use the full pair set for the first high equation.
        eq, tries = find_probe_collision_batched(
            oracle, "high", rng, PAIR_INDICES, seed_low, max_pair_tests=max_pair_tests, batch_pairs=batch_pairs
        )
        cands = solve_first_high(eq, seed_low)
        print(
            f"    first high collision g={eq.g:08x}, pair=({eq.t},{eq.u}), tries={tries}, candidates={len(cands)}",
            file=sys.stderr,
            flush=True,
        )
        collisions = 1
        while len(cands) > candidate_limit and collisions < max_collisions:
            eq, tries = find_probe_collision_batched(
                oracle, "high", rng, PAIR_INDICES, seed_low, max_pair_tests=max_pair_tests, batch_pairs=batch_pairs
            )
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
        seed_high = exact_verify_high_batched(oracle, seed_low, cands, batch_pairs)
        if seed_high is not None:
            break
        print("[!] Exact high verification failed; shrinking and retrying", file=sys.stderr, flush=True)
        candidate_limit = max(1, candidate_limit // 4)

    return ((seed_high & 0xFFFFFFFF) << 32) | seed_low


def main() -> int:
    parser = argparse.ArgumentParser(description="Live Iihash solve with PoW and batched oracle queries")
    parser.add_argument("--host", default="iihash.chals.sekai.team")
    parser.add_argument("--port", type=int, default=1337)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--rng-seed", type=int, default=0x114514)
    parser.add_argument("--candidate-limit", type=int, default=512)
    parser.add_argument("--max-collisions", type=int, default=24)
    parser.add_argument("--max-pair-tests", type=int, default=1_000_000)
    parser.add_argument("--batch-pairs", type=int, default=128)
    parser.add_argument("--query-batch", type=int, default=256)
    parser.add_argument("--no-submit", action="store_true")
    args = parser.parse_args()

    import random

    started = time.time()
    oracle = PowBatchMenuOracle(args.host, args.port, args.timeout, args.query_batch)
    seed = recover_seed_batched(
        oracle,
        random.Random(args.rng_seed),
        args.candidate_limit,
        args.max_collisions,
        args.max_pair_tests,
        args.batch_pairs,
    )
    print(f"[+] recovered seed: 0x{seed:016x}", flush=True)
    print("[*] forging target payload for recovered seed", file=sys.stderr, flush=True)
    payload, _ = forge_for_seed(seed)
    got = oracle.hash(payload)
    print(f"[+] payload length: {len(payload)}", flush=True)
    print(f"[+] payload hex: {payload.hex()}", flush=True)
    print(f"[+] digest: {got.hex()} target={TARGET.hex()} ok={got == TARGET}", flush=True)
    if got != TARGET:
        raise RuntimeError("forged payload did not verify with live oracle")

    if args.no_submit:
        return 0
    text = oracle.submit(payload)
    print(text, flush=True)
    m = FLAG_RE.search(text)
    if m:
        print(f"[+] flag: {m.group(0)}", flush=True)
    else:
        print("[!] no flag parsed from submit response", file=sys.stderr, flush=True)
    print(f"[*] total hash queries: {oracle.hash_queries}; elapsed={time.time() - started:.1f}s", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
