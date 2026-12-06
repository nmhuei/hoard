#!/usr/bin/env python3
# Disco — each 100x100 color block's RGB triplet is 3 ASCII bytes.
# 400x300 = 4 cols x 3 rows = 12 blocks, read left->right, top->bottom.
from PIL import Image
import sys, os

HANDOUT = os.path.join(os.path.dirname(__file__), "..", "..", "..", "handout", "dance.png")
im = Image.open(HANDOUT).convert("RGB")
px = im.load()
out = b""
for row in range(3):
    for col in range(4):
        out += bytes(px[col * 100 + 50, row * 100 + 50])
flag = out.rstrip(b"\x00").decode()
print(flag)
assert flag.startswith("boroCTF{") and flag.endswith("}")
