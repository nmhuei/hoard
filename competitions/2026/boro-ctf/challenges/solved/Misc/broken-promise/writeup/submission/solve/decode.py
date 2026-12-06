#!/usr/bin/env python3
"""
Broken Promise — BoroCTF 2026 — Misc 200 pts
Zero-width character steganography decoder.

Usage:
    pbpaste | python3 decode.py          # macOS (paste raw post body from clipboard)
    xclip -o | python3 decode.py         # Linux/X11
    python3 decode.py < post.txt         # from file

The raw post body of u/SandevastedMoonboy's r/Edgerunners post contains 416
invisible Unicode characters wedged after the word "Just":
    U+200C (ZERO WIDTH NON-JOINER) -> bit 1
    U+200B (ZERO WIDTH SPACE)      -> bit 0

416 bits / 8 = 52 ASCII bytes -> the flag.
"""

import sys

# The two zero-width codepoints used as steganographic bits
ZWC_MAP = {
    '‌': '1',   # ZERO WIDTH NON-JOINER
    '​': '0',   # ZERO WIDTH SPACE
}


def decode_zw_stego(text: str) -> str:
    bits = ''.join(ZWC_MAP[ch] for ch in text if ch in ZWC_MAP)
    if not bits:
        return ''
    return ''.join(
        chr(int(bits[i:i + 8], 2))
        for i in range(0, len(bits) - (len(bits) % 8), 8)
    )


if __name__ == '__main__':
    raw = sys.stdin.read()
    result = decode_zw_stego(raw)
    print(result)
    # Expected: boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}
