# oneline6ryp7o — Cryptography (500 pts)

**Flag:** `SEKAI{6777676667666666677676776776777766777777777776777767777776677666666}`

## Challenge

> how hard can six seven be

No handout files. The entire challenge is the one-line Python snippet:

```python
assert __import__('re').match('SEKAI{[67]{67}}$',flag:=input()) and not int.from_bytes(flag.encode())%~(6+~7)**67
```

The flag must match `SEKAI{[67]{67}}` (prefix, 67 characters each either `'6'` or `'7'`, closing brace) **and** the integer representation of the flag must be divisible by the expression `~(6+~7)**67`.

## Recon

No handout — the challenge is a pure Python one-liner pyjail-style crypto constraint. The only inputs are:

- The regex: flag must be `SEKAI{` + 67 characters from `{6,7}` + `}`. Total flag length = 74 characters.
- The divisibility: `int.from_bytes(flag.encode())` (big-endian) must be $\equiv 0 \pmod{~(6+~7)^{67}}$.

The task reduces to evaluating the modulus and then solving $2^{67}$ possible flags efficiently.

## Vulnerability / key insight

**Key insight 1 — Python operator precedence decodes the modulus.**

The expression `~(6+~7)**67` is parsed by Python as `~((6+~7)**67)` (not `(~(6+~7))**67`) because `**` binds more tightly than unary `~`. Evaluating step by step:

$$\tilde{7} = -8 \quad\text{(bitwise NOT: } \mathtt{\sim}n = -(n+1)\text{)}$$

$$6 + \tilde{7} = 6 + (-8) = -2$$

$$(-2)^{67} = -(2^{67}) \quad\text{(odd exponent preserves sign)}$$

$$\tilde{(-(2^{67}))} = 2^{67} - 1$$

So the modulus is $M = 2^{67} - 1$, a Mersenne number (and in fact a Mersenne prime).

**Key insight 2 — modular structure turns the body into 67 independent bits.**

With big-endian `int.from_bytes`, byte at index $i$ (0-indexed, $0 \le i \le 73$) contributes $v_i \cdot 2^{8(73-i)}$ to the integer. Modulo $M = 2^{67}-1$ we have $2^{67} \equiv 1$, so every exponent reduces mod 67:

$$2^{8(73-i)} \bmod M = 2^{8(73-i) \bmod 67}$$

The prefix bytes (`SEKAI{`) occupy indices 0–5 and the suffix (`}`) occupies index 73; these are fixed. The 67 body bytes occupy indices 6–72. For body position $j$ ($0 \le j \le 66$):

$$\text{exponent}_j = 8 \cdot (73 - (6 + j)) \bmod 67 = 8(67 - j) \bmod 67$$

Because $\gcd(8, 67) = 1$ (67 is prime and $67 \nmid 8$), as $j$ ranges over $0, \ldots, 66$ the values $8(67-j) \bmod 67$ are a permutation of $\{0, 1, \ldots, 66\}$. Each body position controls a **distinct** bit-position in a 67-bit exponent space.

**Key insight 3 — flipping `'6'` to `'7'` adds exactly one power of two.**

The two legal body characters are `'6'` = 0x36 and `'7'` = 0x37. Their difference is 1, so changing position $j$ from `'6'` to `'7'` adds exactly $2^{\text{exponent}_j} \pmod{M}$ to the flag's integer value. Since each $\text{exponent}_j$ is distinct, the 67 body characters form a complete basis for $\mathbb{Z}/(2^{67}-1)\mathbb{Z}$ in the sense that any target value is achievable by choosing a unique subset to flip.

**The solve:** compute the baseline integer for `"SEKAI{" + "6"*67 + "}"`, compute the target residue $t = -\text{base} \bmod M$, then for each body position $j$ set `'7'` if bit $\text{exponent}_j$ of $t$ is 1, else keep `'6'`. This gives a unique solution in $O(67)$ operations.

## Exploitation

**Step 1 — confirm the modulus.**

```python
assert ~(6 + ~7) ** 67 == 2**67 - 1
```

**Step 2 — build the baseline integer and target.**

```python
M = 2**67 - 1
base = int.from_bytes(b"SEKAI{" + b"6" * 67 + b"}", "big")
target = (-base) % M
```

**Step 3 — assign each body position.**

For body position `j` (0-indexed), the absolute byte index in the 74-byte flag is `6 + j`. The big-endian exponent is `8 * (73 - (6 + j)) % 67`.

```python
total_len = 74
body = []
for j in range(67):
    absolute_index = 6 + j
    exponent = (8 * (total_len - 1 - absolute_index)) % 67
    body.append("7" if (target >> exponent) & 1 else "6")
flag = "SEKAI{" + "".join(body) + "}"
```

**Step 4 — verify against the original assertion.**

```python
assert __import__("re").match("SEKAI{[67]{67}}$", flag) \
       and not int.from_bytes(flag.encode()) % ~(6 + ~7) ** 67
```

**Full solve script** (`solve/attempt-gpt-01/solve.py`):

```python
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
```

## Flag + lesson

`SEKAI{6777676667666666677676776776777766777777777776777767777776677666666}`

**Why it worked:** The one-liner's divisibility check is a disguised constraint modulo $2^{67}-1$. Python's operator precedence (`**` over unary `~`) encodes the modulus in a deliberately obfuscated way. Once decoded, the Mersenne structure ($2^{67} \equiv 1$) means big-endian byte exponents wrap mod 67, and because $\gcd(8, 67)=1$ the 67 body positions are bijectively mapped to the 67 exponent residues. The two legal characters differ by 1 byte value, so each body slot independently controls one bit in the residue space — a direct 67-bit bitmask read from the negated baseline, with no searching required.

**Reusable lesson:** When a CTF crypto primitive restricts choices to two values that differ by 1 and maps positions to independent powers of 2 modulo a prime (or Mersenne number), the constraint collapses to a single bitmask extraction — no exponential search, no lattice, just arithmetic. The entry cost is correctly parsing the source expression to identify the modulus.
