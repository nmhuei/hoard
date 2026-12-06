# Disco · Crypto · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{nEv3r_l0$e_YoU4_Be@t}`

## Challenge

> "The hexagonal colors are simply beautiful."

Single handout file: `dance.png` (~1.1 KB). No remote service.

## Recon

Opening `dance.png` in any viewer reveals a plain 400×300 image composed of solid-colored rectangular blocks — no gradient, no texture, no visible text. The palette looks deliberately chosen and the block structure is unusually regular. Running `file` and `exiftool` shows nothing beyond standard PNG metadata.

Dimensions: **400 × 300 px**. Divide by a natural block size of 100 px per side:

$$\frac{400}{100} \times \frac{300}{100} = 4 \text{ cols} \times 3 \text{ rows} = 12 \text{ blocks}$$

Sampling the center pixel of each block gives 12 distinct RGB triplets. The word "hexagonal" in the prompt is a nudge: hex color codes. More pointedly, "disco" evokes colored lights — colored blocks.

## Vulnerability / key insight

**Steganographic pixel encoding: three ASCII bytes packed into one RGB triplet.**

Each of the 12 $100 \times 100$ solid blocks encodes **3 ASCII characters** — one per channel (R, G, B). Reading blocks left-to-right, top-to-bottom and concatenating $R_i G_i B_i$ for each block $i$ spells out the flag, padded with `\x00` bytes to fill unused blocks.

This is a classic "data hidden in plain sight" pattern: the challenge authors mapped every 3-character slice of the flag to an RGB color, then painted a block in that color. The blocks are large enough that compression artefacts cannot corrupt the values — every pixel in a block has exactly the same color, so even sampling a single pixel suffices.

General lesson: when a stego image has visually obvious structure (grid of solid colors, unusually regular blocks, a "hexagonal / hex" prompt), think about whether the **raw channel values** could be data rather than visual design. Byte values $32$–$126$ are printable ASCII; the moment a triplet falls in that range it is almost certainly text.

## Exploitation

Pillow (PIL) makes this one-liner:

```python
#!/usr/bin/env python3
# Disco — each 100x100 color block's RGB triplet is 3 ASCII bytes.
# 400x300 = 4 cols x 3 rows = 12 blocks, read left->right, top->bottom.
from PIL import Image
import sys, os

HANDOUT = os.path.join(os.path.dirname(__file__), "..", "..", "handout", "dance.png")
im = Image.open(HANDOUT).convert("RGB")
px = im.load()
out = b""
for row in range(3):
    for col in range(4):
        out += bytes(px[col * 100 + 50, row * 100 + 50])
flag = out.rstrip(b"\x00").decode()
print(flag)
assert flag.startswith("boroCTF{") and flag.endswith("}")
```

Step-by-step walkthrough:

1. Open the image as RGB (ensure no alpha channel confusion).
2. Sample one pixel near the center of each block — `px[col*100 + 50, row*100 + 50]` — giving an `(R, G, B)` tuple.
3. Convert the tuple to raw bytes with `bytes(...)` and concatenate across all 12 blocks.
4. Strip trailing `\x00` bytes (the last few blocks are black = 0x000000, padding).
5. Decode as ASCII to obtain the flag.

Block-by-block decode (first two blocks to verify):

| Block | (col, row) | RGB | Bytes |
|-------|-----------|-----|-------|
| 0 | (0, 0) | (98, 111, 114) | `b`, `o`, `r` |
| 1 | (1, 0) | (111, 67, 84) | `o`, `C`, `T` |
| … | … | … | … |

Concatenated: `boroCTF{nEv3r_l0$e_YoU4_Be@t}` followed by null padding.

## Flag & lesson

```
boroCTF{nEv3r_l0$e_YoU4_Be@t}
```

The solve collapses once you recognise that "hexagonal colors" = hex color codes = RGB triplets = ASCII bytes. For any stego challenge featuring a visually regular, solid-color image: sample per-block RGB values and check if they fall in printable ASCII range — the flag may be sitting in the color palette itself.
