#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import re
import socket
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP, getcontext
from pathlib import Path

getcontext().prec = 900
getcontext().Emax = 999999999
getcontext().Emin = -999999999

ROOT = Path(__file__).resolve().parent
ENDPOINT = ROOT / "endpoint.txt"
LOCAL_BIN = ROOT / "extract" / "chal" / "chall"
DEFAULT_B = "3e89"
SPLIT_LOW = Decimal(10**18)
SPLIT_HIGH = Decimal(4 * 10**18)
Y_LOW = Decimal(10**12)
Y_HIGH = Decimal(9 * 10**12)


def initial_payload(b_text: str) -> bytes:
    return f"1 1\n1 1\n0\n{b_text}\nblend 3\n".encode()


def matmul(A, Bm):
    return [
        [
            A[0][0] * Bm[0][0] + A[0][1] * Bm[1][0],
            A[0][0] * Bm[0][1] + A[0][1] * Bm[1][1],
        ],
        [
            A[1][0] * Bm[0][0] + A[1][1] * Bm[1][0],
            A[1][0] * Bm[0][1] + A[1][1] * Bm[1][1],
        ],
    ]


def matpow(A, n: int):
    R = [[Decimal(1), Decimal(0)], [Decimal(0), Decimal(1)]]
    while n:
        if n & 1:
            R = matmul(R, A)
        A = matmul(A, A)
        n >>= 1
    return R


def inv2(M):
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return [[M[1][1] / det, -M[0][1] / det], [-M[1][0] / det, M[0][0] / det]]


def mv(M, v):
    return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]


def parse_oracle(text: str):
    n_match = re.search(r"n =\s*(\d+)", text)
    trace_match = re.search(r"a_plus_d =\s*([^\n]+)", text)
    bc_match = re.search(r"bc =\s*([^\n]+)", text)
    c_match = re.search(r"C =\s*(\[.*\])\s*T:", text, re.S)
    if not (n_match and trace_match and bc_match and c_match):
        raise ValueError("oracle output did not contain n/trace/bc/C")
    n = int(n_match.group(1))
    trace = Decimal(trace_match.group(1).strip())
    bc = Decimal(bc_match.group(1).strip())
    pairs = [
        (Decimal(a), Decimal(b))
        for a, b in re.findall(r"\(([^,()]+),([^,()]+)\)", c_match.group(1))
    ]
    if not pairs:
        raise ValueError("no C pairs parsed")
    return n, trace, bc, pairs


def decode_vectors_with_matrix(A, n: int, pairs):
    Minv = inv2(matpow(A, n))
    return [mv(Minv, pair) for pair in pairs]


def decode_with_matrix(A, n: int, pairs) -> str:
    vectors = decode_vectors_with_matrix(A, n, pairs)
    chars: list[str] = []
    for x, _ in vectors:
        value = int(x.to_integral_value(rounding=ROUND_HALF_UP))
        if not 0 <= value <= 255:
            raise ValueError(f"decoded byte out of range: {value}")
        chars.append(chr(value))
    return "".join(chars)


def printable_token(token: str) -> bool:
    return len(token) == 32 and all(0x21 <= ord(ch) <= 0x7e for ch in token)


def score_vectors(vectors) -> tuple[int, int, Decimal, str]:
    printable = 0
    y_in_range = 0
    err = Decimal(0)
    chars: list[str] = []
    for x, y in vectors:
        xi = int(x.to_integral_value(rounding=ROUND_HALF_UP))
        yi = y.to_integral_value(rounding=ROUND_HALF_UP)
        err += abs(x - Decimal(xi)) + abs(y - yi) / Decimal(10**10)
        if 0x21 <= xi <= 0x7e:
            printable += 1
            chars.append(chr(xi))
        else:
            chars.append("?")
        if Y_LOW <= yi <= Y_HIGH:
            y_in_range += 1
    return printable, y_in_range, err, "".join(chars)


def decode_by_split_search(n: int, trace: Decimal, bc: Decimal, pairs, b_value: Decimal) -> str | None:
    c = bc / b_value
    s = trace / Decimal(2)
    rows = []
    for sign in (Decimal(1), Decimal(-1)):
        for idx in range(41):
            r = sign * (SPLIT_LOW + (SPLIT_HIGH - SPLIT_LOW) * Decimal(idx) / Decimal(40))
            A = [[s + r, b_value], [c, s - r]]
            try:
                printable, y_in_range, err, token = score_vectors(
                    decode_vectors_with_matrix(A, n, pairs)
                )
            except Exception:
                continue
            if printable == 32 and y_in_range == 32 and printable_token(token):
                rows.append((err, token))
    if not rows:
        return None
    rows.sort(key=lambda row: row[0])
    return rows[0][1]


def decode_token(text: str, b_value: Decimal) -> str:
    n, trace, bc, pairs = parse_oracle(text)
    c = bc / b_value
    split_token = decode_by_split_search(n, trace, bc, pairs, b_value)
    if split_token is not None:
        return split_token
    candidates = [
        [[Decimal(0), b_value], [c, trace]],
        [[trace, b_value], [c, Decimal(0)]],
        [[trace / 2, b_value], [c, trace / 2]],
        [[Decimal(1), b_value], [c, trace - Decimal(1)]],
        [[trace - Decimal(1), b_value], [c, Decimal(1)]],
    ]
    errors: list[str] = []
    decoded: list[str] = []
    for A in candidates:
        try:
            token = decode_with_matrix(A, n, pairs)
            decoded.append(token)
            if printable_token(token):
                return token
        except Exception as exc:
            errors.append(str(exc))
    if decoded:
        return decoded[0]
    raise ValueError("; ".join(errors) or "no matrix representative decoded")


def read_until_sock(sock: socket.socket, marker: bytes, limit: int = 8_000_000) -> bytes:
    data = bytearray()
    while marker not in data:
        chunk = sock.recv(65536)
        if not chunk:
            break
        data.extend(chunk)
        if len(data) > limit:
            raise RuntimeError("remote output too large before marker")
    return bytes(data)


def solve_remote_once(host: str, port: int, timeout: float, b_text: str) -> str:
    b_value = Decimal(b_text)
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.settimeout(timeout)
        sock.sendall(initial_payload(b_text))
        oracle = read_until_sock(sock, b"T:")
        token = decode_token(oracle.decode("latin-1", errors="replace"), b_value)
        sock.sendall(token.encode("latin-1") + b"\n")
        tail = read_until_sock(sock, b"}", limit=1_000_000)
    return (oracle + token.encode("latin-1") + b"\n" + tail).decode(
        "latin-1", errors="replace"
    )


def solve_remote(host: str, port: int, timeout: float, b_text: str, attempts: int) -> str:
    errors: list[str] = []
    for idx in range(attempts):
        try:
            transcript = solve_remote_once(host, port, timeout, b_text)
            (ROOT / f"remote_attempt_{idx:02d}.out").write_text(transcript)
            if re.search(r"NHNC\{[^}\n]*\}", transcript):
                return transcript
            errors.append(f"attempt {idx}: no flag in transcript")
        except Exception as exc:
            msg = f"attempt {idx}: {type(exc).__name__}: {exc}"
            errors.append(msg)
            (ROOT / f"remote_attempt_{idx:02d}.out").write_text(msg + "\n")
    raise RuntimeError("; ".join(errors))


def solve_local_once(timeout: float, b_text: str) -> str:
    b_value = Decimal(b_text)
    cwd = LOCAL_BIN.parent
    p = subprocess.Popen(
        [str(LOCAL_BIN)],
        cwd=str(cwd),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    assert p.stdin is not None and p.stdout is not None
    p.stdin.write(initial_payload(b_text))
    p.stdin.flush()
    data = bytearray()
    while b"T:" not in data:
        chunk = p.stdout.read(1)
        if not chunk:
            break
        data.extend(chunk)
        if len(data) > 8_000_000:
            raise RuntimeError("local output too large before marker")
    token = decode_token(data.decode("latin-1", errors="replace"), b_value)
    p.stdin.write(token.encode("latin-1") + b"\n")
    p.stdin.flush()
    try:
        tail, _ = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        p.kill()
        tail, _ = p.communicate()
    return (bytes(data) + token.encode("latin-1") + b"\n" + tail).decode(
        "latin-1", errors="replace"
    )


def solve_local(timeout: float, b_text: str, attempts: int) -> str:
    errors: list[str] = []
    for idx in range(attempts):
        try:
            transcript = solve_local_once(timeout, b_text)
            (ROOT / f"local_attempt_{idx:02d}.out").write_text(transcript)
            if re.search(r"NHNC\{[^}\n]*\}", transcript):
                return transcript
            errors.append(f"attempt {idx}: no flag in transcript")
        except Exception as exc:
            msg = f"attempt {idx}: {type(exc).__name__}: {exc}"
            errors.append(msg)
            (ROOT / f"local_attempt_{idx:02d}.out").write_text(msg + "\n")
    raise RuntimeError("; ".join(errors))


def endpoint_from_file() -> tuple[str, int]:
    host, port = ENDPOINT.read_text().strip().split()
    return host, int(port)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host")
    ap.add_argument("--port", type=int)
    ap.add_argument("--local", action="store_true")
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--b", default=DEFAULT_B)
    ap.add_argument("--attempts", type=int, default=8)
    args = ap.parse_args()
    if args.local:
        transcript = solve_local(args.timeout, args.b, args.attempts)
    else:
        host, port = (args.host, args.port) if args.host and args.port else endpoint_from_file()
        transcript = solve_remote(host, int(port), args.timeout, args.b, args.attempts)
    (ROOT / "last_solve_transcript.out").write_text(transcript)
    sys.stdout.write(transcript)
    flags = re.findall(r"NHNC\{[^}\n]*\}", transcript)
    if flags:
        print(f"\nFLAG={flags[-1]}")
    return 0 if flags else 1


if __name__ == "__main__":
    raise SystemExit(main())
