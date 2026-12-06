#!/usr/bin/env python3
import argparse
import math
import re
import socket
import sys
import time


FLAG_RE = re.compile(rb"grey\{[^}\r\n]*\}")


class BufferedSocket:
    def __init__(self, sock):
        self.sock = sock
        self.buf = b""

    def recv_until(self, token, timeout=8.0):
        deadline = time.monotonic() + timeout
        while token not in self.buf:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"timed out waiting for {token!r}; buffer={self.buf[:200]!r}")
            self.sock.settimeout(remaining)
            chunk = self.sock.recv(4096)
            if not chunk:
                raise EOFError(f"connection closed waiting for {token!r}; buffer={self.buf[:200]!r}")
            self.buf += chunk
        idx = self.buf.index(token) + len(token)
        out, self.buf = self.buf[:idx], self.buf[idx:]
        return out

    def recv_line(self, timeout=8.0):
        return self.recv_until(b"\n", timeout)

    def recv_available(self, timeout=2.0):
        self.sock.settimeout(timeout)
        chunks = [self.buf]
        self.buf = b""
        while True:
            try:
                chunk = self.sock.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)

    def send_line(self, line):
        self.sock.sendall(line + b"\n")


def logistic_nexts(r, eps=1e-12):
    nexts = []
    for a in range(256):
        lo = a / 256.0
        hi = (a + 1) / 256.0
        points = [lo, hi]
        if lo <= 0.5 <= hi:
            points.append(0.5)
        values = [r * x * (1.0 - x) for x in points]
        mn = max(0.0, min(values) - eps)
        mx = min(1.0, max(values) + eps)

        possible = []
        for b in range(256):
            blo = b / 256.0
            bhi = (b + 1) / 256.0
            if mx >= blo - eps and mn <= bhi + eps:
                possible.append(b)
        nexts.append(possible)
    return nexts


def edge_relations(r, ciphertext):
    nexts = logistic_nexts(r)
    relations = []
    for residue in range(16):
        pairs = None
        for pos in range(residue, len(ciphertext) - 1, 16):
            current = set()
            c0 = ciphertext[pos]
            c1 = ciphertext[pos + 1]
            for byte0, possible_nexts in enumerate(nexts):
                secret0 = c0 ^ byte0
                for byte1 in possible_nexts:
                    current.add((secret0, c1 ^ byte1))

            pairs = current if pairs is None else pairs & current
            if not pairs:
                raise ValueError(f"no feasible secret-byte transition at residue {residue}")
        relations.append(pairs)
    return relations


def solve_cycle(relations, limit=32):
    adjacency = []
    for relation in relations:
        by_first = {}
        for first, second in relation:
            by_first.setdefault(first, set()).add(second)
        adjacency.append(by_first)

    solutions = []
    for first_byte in sorted(adjacency[0]):
        secret = [first_byte]

        def dfs(residue):
            if len(solutions) >= limit:
                return
            if residue == 15:
                if (secret[15], secret[0]) in relations[15]:
                    solutions.append(bytes(secret))
                return
            for next_byte in sorted(adjacency[residue].get(secret[residue], ())):
                secret.append(next_byte)
                dfs(residue + 1)
                secret.pop()

        dfs(0)
    return solutions


def recover_secret(r, ciphertext):
    relations = edge_relations(r, ciphertext)
    print("edge candidate counts:", " ".join(str(len(x)) for x in relations), file=sys.stderr)
    solutions = solve_cycle(relations)
    if len(solutions) != 1:
        rendered = ", ".join(s.hex() for s in solutions[:8])
        raise ValueError(f"expected one secret, got {len(solutions)}: {rendered}")
    return solutions[0]


def solve_remote(host, port, query_len):
    with socket.create_connection((host, port), timeout=10.0) as sock:
        reader = BufferedSocket(sock)
        banner = reader.recv_until(b"Enter message (in hex): ")
        rr_line = banner.split(b"\n", 1)[0].strip()
        r = float(rr_line)
        print(f"r={r:.15f}", file=sys.stderr)

        reader.send_line(b"00" * query_len)
        ct_line = reader.recv_line(timeout=15.0).strip()
        ciphertext = bytes.fromhex(ct_line.decode())
        if len(ciphertext) != query_len:
            raise ValueError(f"expected {query_len} ciphertext bytes, got {len(ciphertext)}")

        secret = recover_secret(r, ciphertext)
        print(f"secret={secret.hex()}", file=sys.stderr)

        reader.send_line(secret.hex().encode())
        final = reader.recv_available(timeout=4.0)
        match = FLAG_RE.search(final)
        if not match:
            raise ValueError(f"secret sent but no flag seen; output={final!r}")
        return match.group(0).decode(), secret.hex(), final.decode(errors="replace")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="challs.nusgreyhats.org")
    parser.add_argument("--port", type=int, default=34067)
    parser.add_argument("--query-len", type=int, default=1800)
    args = parser.parse_args()

    flag, secret_hex, transcript = solve_remote(args.host, args.port, args.query_len)
    print(f"FLAG={flag}")
    print(f"SECRET_HEX={secret_hex}")
    print("TRANSCRIPT_BEGIN")
    print(transcript, end="" if transcript.endswith("\n") else "\n")
    print("TRANSCRIPT_END")


if __name__ == "__main__":
    main()
