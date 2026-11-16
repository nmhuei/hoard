#!/usr/bin/env python3
"""
Solution for: Hic Sunt Dracones (Cryptography)
Recovers the flag from Dragon curve coordinate traces with alternating displacement.
"""
from pathlib import Path


def solve():
    challenge_dir = Path(__file__).resolve().parent.parent / "challenge"
    output_path = challenge_dir / "output.txt"
    data = output_path.read_text().strip()

    part_x, _ = data.split("XY")
    xs = [int(x) for x in part_x.split("X")[1:]]

    # Target prefix is "FortID{"
    # For even indices, xs[i] is unshifted: char = chr(xs[i] // 20)
    # For odd indices:
    # i % 4 == 1 has displacement +shift
    # i % 4 == 3 has displacement -shift
    # We recover shift from the second character 'o' (ord('o') = 111, k = 20):
    candidate_shifts = [xs[1] - (ord("o") * 20 + j) for j in range(1, 20)]

    for shift in candidate_shifts:
        chars = []
        for i, x in enumerate(xs):
            if i % 2 == 0:
                val = x
            elif i % 4 == 1:
                val = x - shift
            else:
                val = x + shift
            chars.append(chr(val // 20))
        flag = "".join(chars)
        if flag.startswith("FortID{") and flag.endswith("}"):
            return flag

    raise ValueError("Flag reconstruction failed")


if __name__ == "__main__":
    flag = solve()
    print(f"[+] Flag: {flag}")
