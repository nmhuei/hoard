#!/usr/bin/env python3
"""A basic start (BoroCTF Crypto) — the 'new base encoding' is base91."""

CIPHER = ('j2_1+iZB_6AveF[p/Uxg,WT[#F]4pE&m:%gZ6=0{8!Z%F.0Dj2_1rjZB!8O;R@RnqM'
          '_1:WGk$yV%J_;mz2gZY^rN$F90axFl]UgZk>;N%y60;mYiSP8=SH)S<Ry*yCrbVu'
          '_15Wy{L%;EU,fr&A2N|ir}XxI(pBZ%w<d9P')

ALPHABET = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "abcdefghijklmnopqrstuvwxyz"
            "0123456789!#$%&()*+,./:;<=>?@[]^_`{|}~\"")
DEC = {c: i for i, c in enumerate(ALPHABET)}


def b91decode(s):
    v = -1; b = 0; n = 0; out = bytearray()
    for ch in s:
        if ch not in DEC:
            continue
        c = DEC[ch]
        if v < 0:
            v = c
        else:
            v += c * 91
            b |= v << n
            n += 13 if (v & 8191) > 88 else 14
            while n > 7:
                out.append(b & 255); b >>= 8; n -= 8
            v = -1
    if v >= 0:
        out.append((b | v << n) & 255)
    return bytes(out)


if __name__ == "__main__":
    pt = b91decode(CIPHER).decode()
    print(pt)
    import re
    m = re.search(r"boroCTF\{[^}]*\}", pt)
    print("FLAG:", m.group(0))
