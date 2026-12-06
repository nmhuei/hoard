#!/usr/bin/env python3
import itertools
import base64
import re


def extract_stage1(path="defs.txt"):
    data = open(path, "r", encoding="utf-8", errors="replace").read()
    b64 = re.search(r"xs:base64Binary\(''([^']+)''\)", data)
    if b64:
        data = base64.b64decode(b64.group(1)).decode("latin1")
    m = re.search(r"@Yns8eBcVsEL0PR=0x([0-9a-fA-F]+)", data)
    if not m:
        raise SystemExit("ciphertext not found in defs.txt")
    return bytes.fromhex(m.group(1))


def score_plain(bs):
    good = b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_[]()@#=<>!+-*/.,;'\" \r\n\t%"
    sql_words = [b"SELECT", b"DECLARE", b"FROM", b"WHERE", b"IF", b"BEGIN", b"END", b"EXEC", b"flag"]
    score = 0
    for b in bs:
        if b in good:
            score += 4
        elif 32 <= b < 127:
            score += 1
        else:
            score -= 10
    upper = bs.upper()
    for w in sql_words:
        score += upper.count(w.upper()) * 40
    return score


def xor_with_key(ct, key):
    return bytes(c ^ key[i % len(key)] for i, c in enumerate(ct))


def main():
    ct = extract_stage1()
    candidates_by_pos = []
    for pos in range(4):
        ranked = []
        chunk = ct[pos::4]
        for k in range(256):
            pt = bytes(c ^ k for c in chunk)
            ranked.append((score_plain(pt), k))
        ranked.sort(reverse=True)
        candidates_by_pos.append([k for _, k in ranked[:10]])
        print("pos", pos, [(hex(k), s) for s, k in ranked[:10]])
    ranked_keys = []
    for key in itertools.product(*candidates_by_pos):
        pt = xor_with_key(ct, bytes(key))
        ranked_keys.append((score_plain(pt), bytes(key), pt))
    ranked_keys.sort(reverse=True, key=lambda x: x[0])
    for score, key, pt in ranked_keys[:20]:
        print("\n=== key", key.hex(), repr(key), "score", score, "===")
        print(pt[:1000].decode("latin1", errors="replace"))


if __name__ == "__main__":
    main()
