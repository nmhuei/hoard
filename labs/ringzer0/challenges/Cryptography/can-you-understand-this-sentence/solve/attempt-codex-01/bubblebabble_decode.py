#!/usr/bin/env python3
import argparse

VOWELS = "aeiouy"
CONSONANTS = "bcdfghklmnprstvzx"


def decode_bubblebabble(text: str) -> bytes:
    raw = text.strip().replace("-", "")
    if len(raw) < 5 or raw[0] != "x" or raw[-1] != "x":
        raise ValueError("Bubble Babble text must start and end with x")

    seed = 1
    out = bytearray()
    pos = 1

    while pos < len(raw) - 4:
        v0 = VOWELS.index(raw[pos])
        c1 = CONSONANTS.index(raw[pos + 1])
        v2 = VOWELS.index(raw[pos + 2])
        c3 = CONSONANTS.index(raw[pos + 3])
        c4 = CONSONANTS.index(raw[pos + 4])

        hi = (v0 - (seed % 6)) % 6
        lo = (v2 - (seed // 6)) % 6
        if hi > 3 or lo > 3:
            raise ValueError(f"invalid checksum/vowel state at offset {pos}")

        b1 = (hi << 6) | (c1 << 2) | lo
        b2 = (c3 << 4) | c4
        out.extend([b1, b2])
        seed = (seed * 5 + b1 * 7 + b2) % 36
        pos += 5

    # Odd-length payloads end with one last byte encoded as V C V x.
    if pos == len(raw) - 4:
        v0 = VOWELS.index(raw[pos])
        c1 = CONSONANTS.index(raw[pos + 1])
        v2 = VOWELS.index(raw[pos + 2])
        if raw[pos + 3] != "x":
            raise ValueError("invalid odd-length terminator")

        hi = (v0 - (seed % 6)) % 6
        lo = (v2 - (seed // 6)) % 6
        if hi > 3 or lo > 3:
            raise ValueError("invalid final checksum/vowel state")
        out.append((hi << 6) | (c1 << 2) | lo)
    elif pos != len(raw) - 1:
        raise ValueError("invalid Bubble Babble length")

    return bytes(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ciphertext")
    parser.add_argument("--nonce", default="")
    args = parser.parse_args()
    plaintext = decode_bubblebabble(args.ciphertext).decode("utf-8")
    flag = f"FLAG-{plaintext}"
    if args.nonce:
        print(f"NONCE:{args.nonce}")
    print(f"PLAINTEXT:{plaintext}")
    print(f"FLAG:{flag}")


if __name__ == "__main__":
    main()
