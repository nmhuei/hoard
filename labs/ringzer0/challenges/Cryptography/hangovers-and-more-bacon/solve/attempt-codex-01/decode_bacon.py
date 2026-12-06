#!/usr/bin/env python3
import re
import string

TEXT = """VoiCI unE SUpeRbe reCeTtE cONcontee pAR un GrouPe d'ArtistEs culinaiRe, dONT le BOn Gout et lE SeNs de LA cLasSe n'est limIteE qUe par LE nombre DE cAlOries qU'ils PeUVEnt Ingurgiter. Ces virtuoses de la friteuse vous presente ce petit clip plein de gout savoureux !! We hijack the Bacon Bacon Truck in San Francisco! The cure for your worst Hangovers and more: Bacon True: Science says so"""

BACON24 = "ABCDEFGHIKLMNOPQRSTUWXYZ"
BACON26 = string.ascii_uppercase


def chunks(bits, offset):
    usable = bits[offset:]
    return [usable[i:i + 5] for i in range(0, len(usable) - 4, 5)]


def decode(bits, alphabet):
    out = []
    for chunk in bits:
        value = int(chunk, 2)
        out.append(alphabet[value] if value < len(alphabet) else "?")
    return "".join(out)


def score(s):
    common = ["FLAG", "BACON", "HANG", "OVER", "THE", "TRUE", "SCIENCE"]
    return sum(20 for w in common if w in s) + sum(c in string.ascii_uppercase + "-{}_" for c in s)


def main():
    letters = [(ch, ch.isupper()) for ch in TEXT if ch.isalpha()]
    print(f"letters={len(letters)} groups={len(letters) // 5} remainder={len(letters) % 5}")
    print("case stream:")
    print("".join("B" if up else "A" for _, up in letters))
    results = []
    for upper_bit in (1, 0):
        bits = "".join(str(upper_bit if up else 1 - upper_bit) for _, up in letters)
        label = f"upper={upper_bit}"
        for offset in range(5):
            cs = chunks(bits, offset)
            for name, alphabet in (("24ijuv", BACON24), ("26", BACON26)):
                plain = decode(cs, alphabet)
                results.append((score(plain), label, offset, name, plain))
    for item in sorted(results, reverse=True)[:20]:
        _, label, offset, name, plain = item
        print(f"{label} offset={offset} alphabet={name}: {plain}")

    # Also search for flag-shaped substrings in any result.
    for _, label, offset, name, plain in sorted(results, reverse=True):
        m = re.search(r"FLAG[-{_A-Z0-9}]+", plain)
        if m:
            print(f"CANDIDATE {label} offset={offset} alphabet={name}: {m.group(0)}")


if __name__ == "__main__":
    main()
