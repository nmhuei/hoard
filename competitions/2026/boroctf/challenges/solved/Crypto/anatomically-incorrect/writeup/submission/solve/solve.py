#!/usr/bin/env python3
"""Anatomically Incorrect (BoroCTF Crypto 200).

Step 1: ciphertext = real electron configurations. Sum electrons per
        space-grouped config -> atomic number.
Step 2: atomic numbers index the FICTIONAL circular periodic table in
        handout/table.png (concentric spiral: each period = one ring,
        starts at TOP=90deg, runs COUNTER-CLOCKWISE; P1 center H1/He2;
        ring radii ~ 190/285/430/620/770/910 px; cell counts 8/8/18/18/32/32).
        Anchors verified in image: T3@top of ring1, Pr9@right of ring1.
        Each cell's made-up 2-letter symbol, read in order, = the message.
"""
data = """1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4 1s2 2s2 2p6 3s2 3p6 1s2 2s2 2p6 3s2 3p6
4s2 3d3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d2 1s2 2s2 2p6 3s2 3p6 4s2
3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f13 1s2 2s2 2p6 3s2 3p4 1s2
2s2 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2
5f14 6d9 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6
7s2 5f14 6d10 7p3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6"""
toks = data.split(); groups = []; cur = []
for t in toks:
    if t.startswith("1s") and cur: groups.append(cur); cur = [t]
    else: cur.append(t)
if cur: groups.append(cur)
def el(tok):
    i = len(tok)
    while tok[i-1].isdigit(): i -= 1
    return int(tok[i:])
atomic = [sum(el(x) for x in g) for g in groups]   # [34,18,23,40,101,16,4,111,115,54]
fake = {34:"I",18:"F",23:"Oo",40:"N",101:"Ed",16:"Ht",4:"E",111:"Fl",115:"Ag",54:"S"}
msg = "".join(fake[a] for a in atomic)             # IFOoNEdHtEFlAgS ~ "I FOUND THE FLAGS"
print("Atomic:", atomic)
print("Symbols:", " ".join(fake[a] for a in atomic))
print("FLAG: boroCTF{%s}" % msg)
