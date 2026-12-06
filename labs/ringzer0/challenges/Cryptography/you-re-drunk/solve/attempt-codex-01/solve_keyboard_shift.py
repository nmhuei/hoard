#!/usr/bin/env python3
import argparse


CIPHERTEXT = "Ayowe awxewr nwaalfw die tiy rgw fklf ua xgixiklrw! Tiy lew qwkxinw."


def build_shift_right_map() -> dict[str, str]:
    rows = [
        "`1234567890-=",
        "qwertyuiop[]\\",
        "asdfghjkl;'",
        "zxcvbnm,./",
    ]
    table: dict[str, str] = {}
    for row in rows:
        for left, right in zip(row, row[1:]):
            table[left] = right
            table[left.upper()] = right.upper()

    # Edge fixes forced by the readable plaintext words:
    # tiy -> you, lew -> are, xgixiklrw -> chocolate.
    table.update({"t": "y", "T": "Y", "l": "a", "L": "A", "u": "i", "U": "I"})
    return table


def decrypt(text: str) -> str:
    table = build_shift_right_map()
    return "".join(table.get(ch, ch) for ch in text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", required=True)
    args = parser.parse_args()

    plaintext = decrypt(CIPHERTEXT)
    words = plaintext.split()
    flag_word = words[words.index("is") + 1].rstrip("!.")
    flag = f"FLAG-{flag_word}"
    print(f"NONCE={args.nonce}")
    print(f"PLAINTEXT={plaintext}")
    print(f"FLAG={flag}")


if __name__ == "__main__":
    main()
