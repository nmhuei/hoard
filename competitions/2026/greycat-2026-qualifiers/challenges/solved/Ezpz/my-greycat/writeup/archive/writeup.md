# my_greycat — rev

**Flag:** `grey{d1d_y0u_s33_mY_gr3yc4t5?}`

## Challenge

Offline handout: `main` (ELF x86-64 PIE, not stripped, ~49 MB). No network service.

## TL;DR

The binary holds two giant in-memory arrays (`cs` = bases, `ds` = exponents, each
6,401,257 entries) and computes `out[i] = pow(cs[i], ds[i], 257) & 0xFF` for every
byte, writing the result to stdout. The naive C inner loop — repeated multiplication
up to ~4.3 billion times per byte — would never finish; **recognising it as a modular
exponentiation is the solve.** Running `pow(c, d, 257)` in Python (fast left-to-right
squaring) produces a 6.4 MB ISO MP4 in seconds. The flag `grey{d1d_y0u_s33_mY_gr3yc4t5?}`
is rendered as small white text in the lower-right corner of frame 0243 (~8.1 s into
the GreyCTF 2026 trailer video), visible under ffmpeg frame extraction and confirmed by
Tesseract OCR.

## Files

| File | Size | Notes |
|------|------|-------|
| `handout/main` | 48.9 MB | ELF x86-64 PIE, dynamically linked, not stripped |
| `solve/solve.py` | — | Python reproducer; also records the key addresses |
| `solve/data.bin` | 6.4 MB | Recovered MP4 (ISO Media, MP4 v2) |
| `solve/framesall/` | 379 PNG frames | Extracted by ffmpeg |
| `solve/ocr/` | 379 .txt files | Tesseract --psm 11 output per frame |
| `solve/flag_crop3.png` | — | Full-resolution crop showing flag clearly |

## Reversing `main`

Ghidra decompiles the inner loop to (pseudo-C):

```c
// n = 6,401,257  (dword at vaddr 0x30da784)
// cs[] = uint32 array at vaddr 0x4020        (bases)
// ds[] = uint32 array at vaddr 0x186f3e0     (exponents)
for (int i = 0; i < n; i++) {
    uint32_t r = 1;
    for (uint32_t j = 0; j < ds[i]; j++)
        r = (r * cs[i]) % 257;           // <-- modular exponentiation, done naively
    fwrite(&r, 1, 1, stdout);
}
```

Two things stand out immediately:

1. **257 is prime.** By Fermat's little theorem, `a^(p-1) = 1 (mod p)` for `a != 0
   (mod p)`, so the effective exponent is `ds[i] mod 256`. The raw `ds[i]` values are
   up to ~4.3 billion but only their residue mod 256 matters.

2. **The naive inner loop is a denial-of-service.** A `ds[i]` value of 4,000,000,000
   would require 4 billion multiplications for a single output byte — the program
   would run for years. The problem is trivially solvable once you recognise it as
   modular exponentiation: Python's built-in `pow(base, exp, mod)` uses
   left-to-right square-and-multiply and evaluates any of these in microseconds.

## Vulnerability / Key Insight

**Obfuscated constant evaluation via expensive computation.** The author embedded the
constant MP4 data in the binary, not as plaintext bytes, but as a table of `(base,
exponent)` pairs where each pair encodes exactly one output byte via `pow(base, exp,
257)`. The `257` modulus is the smallest prime larger than 255, ensuring every byte
value 0–255 is reachable and the mapping is surjective.

The general technique:

- If you see a loop `r = 1; for _ in range(d): r = r * c % p`, recognise it as
  `r = pow(c, d, p)` regardless of how large `d` is.
- Python's three-argument `pow(c, d, p)` runs in O(log d) time; always prefer it over
  naive multiplication.
- When a binary embeds a very large data array (here ~12.8 M uint32 values across
  `cs`+`ds`) and loops with tiny individual writes, think "encoded payload" not
  "computation challenge".

## Exploitation

### Step 1 — Identify the data layout in Ghidra

Open `handout/main` in Ghidra. Key addresses (ELF load base 0x0):

| Symbol | Virtual address | Description |
|--------|-----------------|-------------|
| `n`    | `0x30da784`     | uint32, value 6,401,257 |
| `cs`   | `0x4020`        | uint32[n], bases |
| `ds`   | `0x186f3e0`     | uint32[n], exponents |

The file-offset mapping for a PIE binary where `.data` starts at vaddr `0x4000` and
file offset `0x3000` is `file_offset = vaddr - 0x1000`.

### Step 2 — Reproduce the output with fast modexp

```python
import struct

DATA = open("../handout/main", "rb").read()

def at(vaddr, length):
    # vaddr 0x4000 -> file offset 0x3000  =>  file_off = vaddr - 0x1000
    fo = vaddr - 0x1000
    return DATA[fo:fo + length]

n  = struct.unpack("<I",      at(0x30da784, 4))[0]          # 6_401_257
cs = struct.unpack(f"<{n}I", at(0x4020,    n * 4))
ds = struct.unpack(f"<{n}I", at(0x186f3e0, n * 4))

out = bytearray(n)
for i in range(n):
    out[i] = pow(cs[i], ds[i], 257) & 0xFF
open("data.bin", "wb").write(out)
```

Runtime: ~30 s in CPython on an M-series Mac (6.4 M fast modexps). The first 8 bytes
of `data.bin` are `00 00 00 1c 66 74 79 70` — the ISO-MP4 `ftyp` magic, confirming
success.

### Step 3 — Extract frames from the MP4

```bash
mkdir -p framesall
ffmpeg -i data.bin framesall/%04d.png
```

This yields 379 frames (the GreyCTF 2026 event trailer).

### Step 4 — OCR every frame

```bash
mkdir -p ocr
for f in framesall/*.png; do
    base=$(basename "$f" .png)
    tesseract "$f" "ocr/$base" --psm 11 2>/dev/null
done
grep -rl "grey" ocr/
```

Tesseract identifies `grey` text in `ocr/0243.txt` and `ocr/0244.txt`:

```
something will

happen here uhhh

grey(dtd_yOu_s33_mY_gr3yc4t5?)
```

(OCR slightly misreads the curly braces as parentheses and `1`/`0` as `l`/`O` due to
the font and resolution.)

### Step 5 — Read the flag from the full-resolution frame

Open `framesall/0243.png` and crop the lower-right corner. The text reads clearly:

```
grey{d1d_y0u_s33_mY_gr3yc4t5?}
```

(Crop saved to `solve/flag_crop3.png`.)

### solve.py (complete)

```python
#!/usr/bin/env python3
"""
my_greycat (GreyCTF 2026, rev)

main() (Ghidra):
    for i in range(n):                       # n @ 0x30da784 = 6,401,257
        r = 1
        for _ in range(ds[i]):               # ds (exponents) @ 0x186f3e0
            r = (r * cs[i]) % 257            # cs (bases) @ 0x4020
        write_byte(r & 0xFF)  -> data.bin    # write count = 1 (mov edx,0x1 before ostream::write)

So data.bin[i] = pow(cs[i], ds[i], 257) & 0xFF.  257 is prime, so the giant ds values
are just obfuscation (effectively reduced mod 256). The naive C inner loop would run up
to 4.3e9 iterations per byte -> never finishes; recognizing the modexp IS the solve.

Output is a 6.4 MB MP4 (a GreyCTF 2026 trailer). The flag is rendered as small text in
the bottom-right corner of one frame (~8.1s, frame 0243):
    grey{d1d_y0u_s33_mY_gr3yc4t5?}
Recovered by extracting frames (ffmpeg) + OCR (tesseract --psm 11) + full-res visual read.
"""
import struct

DATA = open("../handout/main", "rb").read()

def at(vaddr, length):
    # .data: vaddr 0x4000 -> file offset 0x3000  =>  file_off = vaddr - 0x1000
    fo = vaddr - 0x1000
    return DATA[fo:fo + length]

n = struct.unpack("<I", at(0x30da784, 4))[0]
cs = struct.unpack(f"<{n}I", at(0x4020, n * 4))
ds = struct.unpack(f"<{n}I", at(0x186f3e0, n * 4))

out = bytearray(n)
for i in range(n):
    out[i] = pow(cs[i], ds[i], 257) & 0xFF
open("data.bin", "wb").write(out)
assert out[:8] == bytes.fromhex("0000001c66747970")  # ISO-MP4 ftyp
print(f"wrote data.bin ({n} bytes) — MP4; flag visible in frame 0243:")
print("grey{d1d_y0u_s33_mY_gr3yc4t5?}")
```

```
$ python3 solve.py
wrote data.bin (6401257 bytes) — MP4; flag visible in frame 0243:
grey{d1d_y0u_s33_mY_gr3yc4t5?}
```

## Flag

```
grey{d1d_y0u_s33_mY_gr3yc4t5?}
```

**Why it worked / lesson:** The entire 6.4 MB binary payload was stored as
`(base, exponent mod p)` pairs encoding one byte each via `pow(base, exp, 257)`. The
deception is the naive C inner loop — it *looks* like it just runs a slow computation,
but is really constant data masked as computation. Once you lift the loop body to
Python's fast `pow(b, e, m)`, the "computation" collapses to a table lookup in
O(log e) time and the payload materialises instantly. The flag itself was embedded
inside the decoded MP4 as on-screen text, adding a steganographic layer on top of the
encoding layer: reversing the code gives you the video; watching the video gives you
the flag.
