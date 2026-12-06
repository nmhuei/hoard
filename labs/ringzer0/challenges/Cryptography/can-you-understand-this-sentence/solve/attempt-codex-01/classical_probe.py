#!/usr/bin/env python3
import math
import string

CIPHER = "xipak-comok-repuk-vanik-dytuk-dimyk-sinyx"
ALPHA = string.ascii_lowercase


def caesar(s, shift):
    out = []
    for ch in s:
        if ch in ALPHA:
            out.append(ALPHA[(ALPHA.index(ch) - shift) % 26])
        else:
            out.append(ch)
    return "".join(out)


def affine(s, a, b):
    inv = pow(a, -1, 26)
    out = []
    for ch in s:
        if ch in ALPHA:
            out.append(ALPHA[(inv * (ALPHA.index(ch) - b)) % 26])
        else:
            out.append(ch)
    return "".join(out)


def atbash(s):
    return "".join(ALPHA[25 - ALPHA.index(ch)] if ch in ALPHA else ch for ch in s)


COMMON = {
    "the",
    "and",
    "that",
    "have",
    "for",
    "not",
    "with",
    "you",
    "this",
    "from",
    "sentence",
    "understand",
    "flag",
    "crypto",
    "cryptography",
    "hello",
    "world",
}


def englishish_score(text):
    compact = text.replace("-", " ")
    score = 0
    for w in COMMON:
        if w in compact:
            score += 20 + len(w)
    freqs = {
        "e": 12.7,
        "t": 9.1,
        "a": 8.2,
        "o": 7.5,
        "i": 7.0,
        "n": 6.7,
        "s": 6.3,
        "h": 6.1,
        "r": 6.0,
    }
    letters = [c for c in text if c in ALPHA]
    total = len(letters) or 1
    for c, f in freqs.items():
        obs = letters.count(c) / total * 100
        score -= abs(obs - f) / 3
    return score


def print_section(name):
    print(f"\n## {name}")


print(f"cipher={CIPHER}")
print(f"tokens={CIPHER.split('-')}")
print(f"lengths={[len(x) for x in CIPHER.split('-')]}")
print(f"letters={''.join(sorted(set(CIPHER.replace('-', ''))))}")

print_section("caesar")
for shift in range(26):
    pt = caesar(CIPHER, shift)
    print(f"{shift:02d} {pt} score={englishish_score(pt):.2f}")

print_section("affine top")
rows = []
for a in range(26):
    if math.gcd(a, 26) != 1:
        continue
    for b in range(26):
        pt = affine(CIPHER, a, b)
        rows.append((englishish_score(pt), a, b, pt))
for score, a, b, pt in sorted(rows, reverse=True)[:40]:
    print(f"a={a:02d} b={b:02d} score={score:.2f} {pt}")

print_section("atbash")
print(atbash(CIPHER))

