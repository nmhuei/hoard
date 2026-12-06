#!/usr/bin/env python3
import argparse
import re

BLOB = (
    b"1000111000110001000011000111011010011110001100001101011011000011100001110010010100010101101010100110101011010010110010001110111010010101011001010101110100101010001100100111001110001010100010110001010100111010101011001011000101010110100011101011110101000101110"
)


def undo_swap(bits: bytes, swap_pos: int) -> bytes:
    out = b""
    while bits:
        out += bits[: swap_pos - 1] + bits[swap_pos : swap_pos + 1] + bits[swap_pos - 1 : swap_pos]
        bits = bits[swap_pos + 1 :]
    return out


def seven_bit_ascii(bits: bytes) -> str:
    chars = []
    while len(bits) >= 7:
        chars.append(chr(int(bits[:7], 2)))
        bits = bits[7:]
    return "".join(chars)


def candidates() -> list[tuple[int, str]]:
    return [(swap_pos, seven_bit_ascii(undo_swap(BLOB, swap_pos))) for swap_pos in (2, 3)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default="")
    args = parser.parse_args()
    for swap_pos, plaintext in candidates():
        print(f"swap={swap_pos}: {plaintext}")
        match = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", plaintext)
        if match:
            print(f"FLAG: {match.group(0)}")
    if args.nonce:
        print(f"NONCE: {args.nonce}")


if __name__ == "__main__":
    main()
