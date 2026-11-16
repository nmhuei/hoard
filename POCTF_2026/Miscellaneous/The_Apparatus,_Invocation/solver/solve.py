#!/usr/bin/env python3
"""Compute a Lights Out press set for The Apparatus, Invocation.

By default this verifies the returned press set against the published initial
board and prints the coordinates. With --url, it POSTs the set to that URL
(normally the challenge's /complete endpoint) and prints the JSON response.
"""

import argparse
import json
from urllib.request import Request, urlopen

N = 7
INITIAL = [
    1, 1, 0, 0, 1, 0, 0,
    0, 0, 1, 0, 0, 1, 1,
    0, 0, 1, 0, 1, 0, 0,
    0, 1, 1, 1, 0, 1, 0,
    0, 1, 1, 0, 0, 0, 1,
    1, 1, 1, 1, 0, 1, 1,
    1, 1, 0, 0, 1, 1, 1,
]


def solve():
    """Gauss-Jordan elimination over GF(2), with free vars set to zero."""
    width = N * N
    rows = []
    for r in range(N):
        for c in range(N):
            coeff = 0
            for pr in range(N):
                for pc in range(N):
                    if abs(pr - r) + abs(pc - c) <= 1:
                        coeff |= 1 << (pr * N + pc)
            rows.append(coeff | (INITIAL[r * N + c] << width))

    pivot_cols = []
    pivot_row = 0
    for col in range(width):
        pivot = next((i for i in range(pivot_row, width) if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for i in range(width):
            if i != pivot_row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[pivot_row]
        pivot_cols.append(col)
        pivot_row += 1

    if any((row & ((1 << width) - 1)) == 0 and ((row >> width) & 1) for row in rows):
        raise ValueError("The board has no solution")

    mask = 0
    for i, col in enumerate(pivot_cols):
        if (rows[i] >> width) & 1:
            mask |= 1 << col
    clicks = [{"r": i // N, "c": i % N} for i in range(width) if (mask >> i) & 1]

    state = INITIAL[:]
    for click in clicks:
        r, c = click["r"], click["c"]
        for rr, cc in ((r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= rr < N and 0 <= cc < N:
                state[rr * N + cc] ^= 1
    if any(state):
        raise AssertionError("Internal verification failed: board is not dark")
    return clicks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", help="Optional authenticated challenge /complete URL")
    args = parser.parse_args()
    clicks = solve()
    print(f"Verified {len(clicks)} presses clear the 7x7 board.")
    print(json.dumps({"clicks": clicks}, separators=(",", ":")))
    if args.url:
        request = Request(
            args.url,
            data=json.dumps({"clicks": clicks}).encode(),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=30) as response:
            print(f"HTTP {response.status}")
            print(response.read().decode())


if __name__ == "__main__":
    main()
