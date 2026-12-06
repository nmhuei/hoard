# decode_zwc.py
# Zero-width character steganography decoder for "Broken Promise" (BoroCTF 2026 Misc)
#
# Source: raw text of the Reddit post by u/SandevastedMoonboy (r/Edgerunners)
# The 416 hidden characters are inserted immediately after "Just" in the post body.
#
# U+200C (ZERO WIDTH NON-JOINER) = bit 1
# U+200B (ZERO WIDTH SPACE)      = bit 0
#
# Usage: paste the raw post text into `raw` below and run.

raw = """Paste the raw Reddit post text here (copy including invisible characters)."""

ZWC_MAP = {
    '‌': '1',  # ZERO WIDTH NON-JOINER
    '​': '0',  # ZERO WIDTH SPACE
}

bits = ''.join(ZWC_MAP[c] for c in raw if c in ZWC_MAP)

if not bits:
    print("No zero-width characters found — make sure you copied the raw text.")
else:
    flag = ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits) - (len(bits) % 8), 8))
    print(flag)
    # Expected: boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}
