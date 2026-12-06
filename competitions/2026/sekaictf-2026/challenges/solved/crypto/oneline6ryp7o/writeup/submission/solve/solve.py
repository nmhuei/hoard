#!/usr/bin/env python3
"""Solve oneline6ryp7o offline.

The challenge condition is:

    assert re.match('SEKAI{[67]{67}}$', flag) and \
           not int.from_bytes(flag.encode()) % ~(6+~7)**67

Python parses the modulus as ~((6 + ~7) ** 67) = 2**67 - 1.
The 67 variable bytes each shift by 8 bits; since gcd(8, 67) = 1, those
positions cover every exponent modulo 67 exactly once.  Changing one body
character from '6' to '7' adds exactly one power of two modulo 2**67 - 1.
"""

import re

PREFIX = "SEKAI{"
SUFFIX = "}"
BODY_LEN = 67
FLAG_RE = re.compile(r"SEKAI{[67]{67}}$")


def challenge_modulus() -> int:
    # Written this way to mirror the source expression and avoid precedence mistakes.
    return ~(6 + ~7) ** 67


def make_flag() -> str:
    modulus = challenge_modulus()
    assert modulus == 2**67 - 1

    total_len = len(PREFIX) + BODY_LEN + len(SUFFIX)
    base_flag = PREFIX + "6" * BODY_LEN + SUFFIX

    # The target contribution needed from flipping selected variable chars 6 -> 7.
    target = (-int.from_bytes(base_flag.encode(), "big")) % modulus

    body = ["6"] * BODY_LEN
    for j in range(BODY_LEN):
        absolute_index = len(PREFIX) + j
        exponent = (8 * (total_len - 1 - absolute_index)) % BODY_LEN
        if (target >> exponent) & 1:
            body[j] = "7"

    return PREFIX + "".join(body) + SUFFIX


def verify(flag: str) -> None:
    assert FLAG_RE.match(flag), f"bad flag format: {flag!r}"
    assert not int.from_bytes(flag.encode(), "big") % challenge_modulus()

    # Also verify with the exact one-liner expression from the prompt.
    assert __import__("re").match("SEKAI{[67]{67}}$", flag := flag) and not int.from_bytes(flag.encode()) % ~(6 + ~7) ** 67


def main() -> None:
    flag = make_flag()
    verify(flag)
    print(flag)


if __name__ == "__main__":
    main()
