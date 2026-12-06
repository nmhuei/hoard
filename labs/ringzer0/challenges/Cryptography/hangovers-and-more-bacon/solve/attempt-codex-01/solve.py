#!/usr/bin/env python3
import string

TEXT = """VoiCI unE SUpeRbe reCeTtE cONcontee pAR un GrouPe d'ArtistEs culinaiRe, dONT le BOn Gout et lE SeNs de LA cLasSe n'est limIteE qUe par LE nombre DE cAlOries qU'ils PeUVEnt Ingurgiter. Ces virtuoses de la friteuse vous presente ce petit clip plein de gout savoureux !! We hijack the Bacon Bacon Truck in San Francisco! The cure for your worst Hangovers and more: Bacon True: Science says so"""


def main():
    letters = [(ch, ch.isupper()) for ch in TEXT if ch.isalpha()]
    bits = "".join("1" if upper else "0" for _, upper in letters)
    chunks = [bits[i:i + 5] for i in range(0, len(bits) - 4, 5)]
    plaintext = "".join(string.ascii_uppercase[int(chunk, 2)] for chunk in chunks)
    marker = "THEFLAGIS"
    start = plaintext.index(marker) + len(marker)
    # The meaningful Bacon plaintext reads:
    # THE FLAG IS BACON AND JACK DANIELS; the remaining A/Q/I... is normal-case padding.
    payload = plaintext[start:].split("ACAAAAAAAA", 1)[0]
    print(f"PLAINTEXT={plaintext}")
    print(f"FLAG=FLAG-{payload}")


if __name__ == "__main__":
    main()
