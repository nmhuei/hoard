#!/usr/bin/env python3
import argparse
import string


CIPHERTEXT = "SYNTPrfneVfPbbyOhgAbgFrpher"


def caesar(text: str, shift: int) -> str:
    out = []
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    for ch in text:
        if ch in lower:
            out.append(lower[(lower.index(ch) + shift) % 26])
        elif ch in upper:
            out.append(upper[(upper.index(ch) + shift) % 26])
        else:
            out.append(ch)
    return "".join(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    if args.all:
        for shift in range(26):
            print(f"{shift:02d}: {caesar(CIPHERTEXT, shift)}")
        return

    if not args.nonce:
        raise SystemExit("--nonce is required unless --all is used")

    plaintext = caesar(CIPHERTEXT, 13)
    assert plaintext == "FLAGCesarIsCoolButNotSecure"
    flag = "FLAG-" + plaintext.removeprefix("FLAG")
    print(f"NONCE={args.nonce}")
    print(f"PLAINTEXT={plaintext}")
    print(f"FLAG={flag}")


if __name__ == "__main__":
    main()
