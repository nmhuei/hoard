#!/usr/bin/env python3
import random
import subprocess
import sys

BIN = "/work/solve/attempt-codex-01/extracted/polys"
LD = "/work/solve/attempt-codex-01/extracted/ld-linux-x86-64.so.2"
DIR = "/work/solve/attempt-codex-01/extracted"

def poly(idx, deg, coeff=1):
    return ["1", str(idx), str(deg)] + [str((coeff + i) % 1000) for i in range(deg + 1)]

def mul(a, b):
    return ["2", str(a), str(b)]

def add(a, b, c):
    return ["3", str(a), str(b), str(c)]

def show(a):
    return ["4", str(a)]

def run(seq):
    data = ("\n".join(seq + ["5"]) + "\n").encode()
    p = subprocess.run([LD, "--library-path", DIR, BIN], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=2)
    return p.returncode, p.stdout[-200:], p.stderr[-200:]

random.seed(0xC0DE)
interesting = []
for t in range(2000):
    seq = []
    made = []
    for i in range(random.randint(1, 6)):
        op = random.randrange(4)
        if op == 0:
            idx = random.choice(list(range(0, 64)) + list(range(128, 256)))
            deg = random.randrange(0, 17)
            seq += poly(idx, deg, random.randrange(1, 1000))
            if idx < 64:
                made.append(idx)
        elif op == 1 and made:
            a = random.choice(made + list(range(128, 256)))
            b = random.choice(made + list(range(128, 256)))
            seq += mul(a, b)
        elif op == 2 and len(made) >= 2:
            a, b = random.sample(made, 2)
            c = random.choice(made)
            seq += add(a, b, c)
        elif op == 3 and made:
            seq += show(random.choice(made))
    rc, out, err = run(seq)
    if rc not in (0,):
        print("CRASH", t, "rc", rc, "seq", seq, "out", out, "err", err)
        interesting.append((seq, rc))
        if len(interesting) >= 20:
            break

print("interesting", len(interesting))
