#!/usr/bin/env python3
import re

from xor_stage_crack import extract_stage1, xor_with_key, score_plain


KEY = bytes.fromhex("23dc85c8")


def main():
    stage1_ct = extract_stage1()
    stage1 = xor_with_key(stage1_ct, KEY).decode("latin1")
    print("=== stage1 ===")
    print(stage1)
    m = re.search(r"@Yvofu4UJhOsW=0x([0-9a-fA-F]+)", stage1)
    if not m:
        raise SystemExit("second-stage hex not found")
    ct = bytes.fromhex(m.group(1))
    ranked = []
    for shift in range(256):
        pt = bytes((b - shift) % 256 for b in ct)
        ranked.append((score_plain(pt), shift, pt))
    ranked.sort(reverse=True, key=lambda item: item[0])
    for score, shift, pt in ranked[:20]:
        print("\n=== shift", shift, "score", score, "===")
        print(pt.decode("latin1", errors="replace"))


if __name__ == "__main__":
    main()
