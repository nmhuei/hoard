# ufo — Misc (263 pts)

**Flag:** `SEKAI{clankedormiscgod}`

## Challenge

> This app is pretty handy.
>
> **Note:** Wrap the solved flag in `SEKAI{}`

Handout: `misc_ufo.tar.gz` containing a single Android APK `app-release.apk`
(package `com.krauq.universalfileopener`). No network service — pure static analysis.

## Recon

**Handout structure:**

```
handout/
└── misc_ufo/
    └── app-release.apk
```

Running `file` on the APK confirms it is a standard ZIP-format Android package. Decompiling
with jadx reveals the package `com.krauq.universalfileopener`. Key findings from static analysis:

- The app references a **DataStore** key `ambient_trace`, a bitmask that records which of five
  "feature" handlers have fired. Each bit corresponds to one visual trace layer.
- `r7/m0.java` contains a drawing path that is never invoked by normal user interaction; it
  decodes five **21×21 bitmap layers** from five hard-coded byte arrays and OR-composites them.
- Each byte array is 56 bytes long (56 × 8 = 448 bits; the last 7 bits are padding, giving
  exactly $21 \times 21 = 441$ modules).
- Each byte is individually XOR-masked by a position-dependent pseudorandom byte derived from
  a Murmur3-like mixing function keyed on `(layer_index, byte_index)`.

The OR of the five decoded layers is visually recognisable as a **QR version 1 symbol** with
the function patterns (finder squares, timing strips, format/version info, dark module) absent.
The challenge note instructs you to wrap the recovered text in `SEKAI{}`.

## Vulnerability / key insight

### Steganography via layered bitmap decomposition

The challenge embeds a complete QR code payload inside an Android APK using two independent
obfuscation layers:

**Layer 1 — XOR obfuscation of the per-byte bitfield.**
Each layer's 56 bytes are XOR-masked before storage. The mask for byte `idx` in layer `layer`
is derived from a non-keyed, position-dependent hash:

$$
M(\text{layer}, \text{idx}) = \Bigl(\bigl((i_{20} \oplus (i_{20} \gg 16)\bigr) \cdot c_1\bigr)_{\bmod 2^{32}} \oplus \ldots\Bigr) \gg 24
$$

where the constants $c_0 = 461845907$, $c_1 = 2146121005$, $c_2 = 2073254261$ are
Murmur3 mixing constants, and the seed mixes `layer+1` and `idx+17`. Because the function is
deterministic and the constants are known (recoverable from the decompiled Java bytecode), the
mask for every byte can be computed without executing the APK.

**Layer 2 — QR function-pattern stripping across five layers.**
A QR version 1 symbol is $21 \times 21 = 441$ modules. The standard function patterns (three
$7 \times 7$ finder squares with separators, two timing strips, the dark module, and the format
information region) account for roughly 200 fixed-position modules. The author discards these
and distributes the 441 raw module bits across five layers so that no single layer looks like
a QR code. OR-compositing reconstructs the data and function-pattern modules simultaneously —
but because function patterns were never stored, OR of the five layers recovers only the
**data modules**, which is exactly what is needed for decoding.

### QR version 1 codeword extraction

QR v1 encodes 26 codewords (bytes):

- At error-correction level L: **19 data codewords + 7 Reed-Solomon ECC codewords**.

The 208 data bits are read from the 21×21 grid in the standard QR column-pair sweep: starting
at the rightmost column pair $(x=20, x=19)$ and walking left, skipping column 6 (timing),
alternating upward/downward sweep per column pair, skipping any module whose $(x, y)$ falls in
the function-module set, and XOR-ing each read bit with **mask pattern 5**:

$$
\text{mask}_5(r, c) = \bigl((r \cdot c) \bmod 2 + (r \cdot c) \bmod 3\bigr) = 0
$$

The resulting 26 bytes are split into 19 data codewords and 7 ECC codewords. Running the QR-L
Reed-Solomon check (GF(256) with primitive polynomial $x^8 + x^4 + x^3 + x^2 + 1$, generator
$\prod_{i=0}^{6}(x - \alpha^i)$) confirms the decode is error-free.

### QR byte-mode payload

QR byte mode begins with a 4-bit mode indicator `0100` (= 4), followed by an 8-bit character
count, then one byte per character. The 19 data codewords decode to a 16-character string
`clankedormiscgod`.

## Exploitation

### Step 1 — Decompile the APK

```bash
jadx -d jadx_out app-release.apk
```

Locate `r7/m0.java`. Extract the five 56-element `int[]` arrays and the mask-computation
method. The arrays and the mixing constants are the only artefacts needed; the rest of the APK
is irrelevant to the solve.

### Step 2 — Implement the PRNG mask

Reproduce the Java 32-bit arithmetic in Python. Java's `int` silently wraps at $2^{32}$;
Python's arbitrary-precision integers do not, so every multiplication must be masked with
`& 0xFFFFFFFF`:

```python
def u32(x: int) -> int:
    return x & 0xFFFFFFFF

def mask_byte(layer: int, idx: int) -> int:
    i20 = u32(u32((layer + 1) * 461845907) ^ 1831565813 ^ u32((idx + 17) * -2048144789))
    i21 = u32(u32(i20 ^ (i20 >> 16)) * 2146121005)
    i22 = u32(u32(i21 ^ (i21 >> 15)) * -2073254261)
    return ((i22 ^ (i22 >> 16)) >> 24) & 0xFF
```

### Step 3 — Decode and OR the five layers

Each byte encodes 8 module bits; bit `b` of byte `i` sets module at linear position `i*8 + b`
(row-major, $r = \text{pos} // 21$, $c = \text{pos} \% 21$):

```python
def decode_layer(layer: int) -> list[list[int]]:
    grid = [[0]*21 for _ in range(21)]
    for idx, value in enumerate(ARRAYS[layer]):
        bits = value ^ mask_byte(layer, idx)
        while bits:
            bit = (bits & -bits).bit_length() - 1
            pos = idx * 8 + bit
            if pos < 441:
                grid[pos // 21][pos % 21] = 1
            bits &= bits - 1
    return grid

layers = [decode_layer(i) for i in range(5)]
grid = [[0]*21 for _ in range(21)]
for layer in layers:
    for y in range(21):
        for x in range(21):
            grid[y][x] |= layer[y][x]
```

### Step 4 — Mark function modules

Build the set of $(x, y)$ positions that belong to QR v1 function patterns (finder squares
with their one-module separators, horizontal and vertical timing strips, format information
bits around the top-left finder, and the dark module at $(8, 13)$):

```python
def function_modules() -> set[tuple[int, int]]:
    f: set[tuple[int, int]] = set()
    def mark_finder(x0, y0):
        for y in range(y0 - 1, y0 + 8):
            for x in range(x0 - 1, x0 + 8):
                if 0 <= x < 21 and 0 <= y < 21:
                    f.add((x, y))
    mark_finder(0, 0); mark_finder(14, 0); mark_finder(0, 14)
    for i in range(8, 13):
        f.add((i, 6)); f.add((6, i))
    f.add((8, 13))
    for i in range(9):
        if i != 6:
            f.add((8, i)); f.add((i, 8))
    for i in range(8):
        f.add((20 - i, 8)); f.add((8, 20 - i))
    return f
```

### Step 5 — Extract the 26 codewords under mask 5

Sweep column pairs right-to-left, alternating up/down, XOR with mask 5 predicate:

```python
def qr_mask_5(y, x): return ((y * x) % 2 + (y * x) % 3) == 0

def extract_codewords(grid):
    function = function_modules()
    bits = []
    upward = True
    x = 20
    while x > 0:
        if x == 6: x -= 1
        rows = range(20, -1, -1) if upward else range(21)
        for y in rows:
            for xx in (x, x - 1):
                if (xx, y) in function: continue
                bit = grid[y][xx]
                if qr_mask_5(y, xx): bit ^= 1
                bits.append(bit)
        upward = not upward
        x -= 2
    return [sum(bits[i+j] << (7-j) for j in range(8)) for i in range(0, len(bits), 8)]
```

### Step 6 — Verify with QR-L Reed-Solomon ECC

Implement GF(256) under $x^8 + x^4 + x^3 + x^2 + 1$ (primitive 0x11D), build the degree-7
generator polynomial $\prod_{i=0}^{6}(x - \alpha^i)$, and verify that the 7 computed ECC
bytes match the last 7 codewords:

```python
assert rs_ecc(codewords[:19], 7) == codewords[19:]
```

A passing assertion confirms the correct mask and ECC level were used.

### Step 7 — Parse byte-mode payload

```python
def decode_qr_byte_payload(data):
    bits = "".join(f"{b:08b}" for b in data)
    mode   = int(bits[:4],  2)   # must be 4 (byte mode)
    length = int(bits[4:12], 2)
    payload = bytes(int(bits[12 + 8*i : 20 + 8*i], 2) for i in range(length))
    return payload.decode()
```

### Final solver (self-contained)

`solve/attempt-codex-01/solve.py` — runs in any Python 3.8+ environment, zero dependencies:

```python
#!/usr/bin/env python3
from __future__ import annotations

N = 21

ARRAYS = [
    [118, 210, 104, 186, 26, 106, 72, 223, 100, 211, 224, 18, 33, 45, 219, 16, 53, 83, 49, 41, 165, 231, 4, 33, 155, 214, 247, 253, 1, 47, 248, 56, 239, 57, 46, 229, 246, 153, 230, 118, 190, 219, 78, 243, 133, 249, 224, 106, 106, 63, 204, 75, 106, 22, 100, 40],
    [16, 224, 137, 160, 57, 77, 181, 214, 172, 134, 102, 46, 187, 215, 208, 141, 193, 133, 133, 205, 7, 105, 141, 96, 207, 77, 242, 195, 156, 184, 228, 96, 10, 123, 11, 246, 147, 150, 120, 160, 184, 59, 120, 141, 216, 45, 192, 83, 216, 186, 250, 243, 55, 7, 168, 6],
    [83, 218, 104, 143, 137, 155, 45, 196, 201, 119, 110, 200, 66, 213, 50, 45, 220, 55, 72, 89, 30, 250, 150, 158, 183, 104, 240, 156, 71, 86, 195, 113, 156, 127, 50, 241, 196, 37, 39, 6, 125, 89, 213, 187, 38, 249, 48, 120, 52, 63, 229, 183, 155, 28, 126, 123],
    [204, 215, 0, 44, 85, 0, 45, 59, 245, 88, 238, 159, 162, 22, 23, 227, 154, 196, 111, 42, 209, 201, 153, 55, 204, 194, 147, 171, 174, 145, 194, 202, 178, 1, 237, 211, 47, 105, 15, 222, 252, 57, 237, 119, 16, 204, 247, 64, 37, 67, 49, 222, 160, 247, 171, 3],
    [37, 106, 34, 213, 37, 70, 91, 150, 61, 85, 183, 79, 88, 191, 30, 218, 169, 124, 231, 124, 106, 108, 163, 55, 213, 83, 164, 22, 88, 120, 121, 206, 185, 79, 51, 215, 214, 236, 99, 165, 8, 94, 118, 87, 189, 130, 236, 45, 208, 216, 217, 33, 232, 155, 33, 48],
]


def u32(x: int) -> int:
    return x & 0xFFFFFFFF


def mask_byte(layer: int, idx: int) -> int:
    i20 = u32(u32((layer + 1) * 461845907) ^ 1831565813 ^ u32((idx + 17) * -2048144789))
    i21 = u32(u32(i20 ^ (i20 >> 16)) * 2146121005)
    i22 = u32(u32(i21 ^ (i21 >> 15)) * -2073254261)
    return ((i22 ^ (i22 >> 16)) >> 24) & 0xFF


def decode_layer(layer: int) -> list[list[int]]:
    grid = [[0 for _ in range(N)] for _ in range(N)]
    for idx, value in enumerate(ARRAYS[layer]):
        bits = value ^ mask_byte(layer, idx)
        while bits:
            bit = (bits & -bits).bit_length() - 1
            pos = idx * 8 + bit
            if pos < N * N:
                grid[pos // N][pos % N] = 1
            bits &= bits - 1
    return grid


def function_modules() -> set[tuple[int, int]]:
    f: set[tuple[int, int]] = set()

    def mark_finder(x0: int, y0: int) -> None:
        for y in range(y0 - 1, y0 + 8):
            for x in range(x0 - 1, x0 + 8):
                if 0 <= x < N and 0 <= y < N:
                    f.add((x, y))

    mark_finder(0, 0)
    mark_finder(N - 7, 0)
    mark_finder(0, N - 7)
    for i in range(8, N - 8):
        f.add((i, 6))
        f.add((6, i))
    f.add((8, 13))
    for i in range(9):
        if i != 6:
            f.add((8, i))
            f.add((i, 8))
    for i in range(8):
        f.add((N - 1 - i, 8))
        f.add((8, N - 1 - i))
    return f


def qr_mask_5(y: int, x: int) -> bool:
    return ((y * x) % 2 + (y * x) % 3) == 0


def extract_codewords(grid: list[list[int]]) -> list[int]:
    function = function_modules()
    bits: list[int] = []
    upward = True
    x = N - 1
    while x > 0:
        if x == 6:
            x -= 1
        rows = range(N - 1, -1, -1) if upward else range(N)
        for y in rows:
            for xx in (x, x - 1):
                if (xx, y) in function:
                    continue
                bit = grid[y][xx]
                if qr_mask_5(y, xx):
                    bit ^= 1
                bits.append(bit)
        upward = not upward
        x -= 2
    return [sum(bits[i + j] << (7 - j) for j in range(8)) for i in range(0, len(bits), 8)]


def gf_tables() -> tuple[list[int], list[int]]:
    exp = [0] * 512
    log = [0] * 256
    x = 1
    for i in range(255):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x & 0x100:
            x ^= 0x11D
    for i in range(255, 512):
        exp[i] = exp[i - 255]
    return exp, log


GF_EXP, GF_LOG = gf_tables()


def gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return GF_EXP[GF_LOG[a] + GF_LOG[b]]


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            out[i + j] ^= gf_mul(av, bv)
    return out


def rs_ecc(data: list[int], nsym: int) -> list[int]:
    gen = [1]
    for i in range(nsym):
        gen = poly_mul(gen, [1, GF_EXP[i]])
    msg = data + [0] * nsym
    for i in range(len(data)):
        coef = msg[i]
        if coef:
            for j, gj in enumerate(gen):
                msg[i + j] ^= gf_mul(gj, coef)
    return msg[-nsym:]


def decode_qr_byte_payload(data: list[int]) -> str:
    bits = "".join(f"{b:08b}" for b in data)
    mode = int(bits[:4], 2)
    length = int(bits[4:12], 2)
    assert mode == 4
    payload = bytes(int(bits[12 + 8 * i:20 + 8 * i], 2) for i in range(length))
    return payload.decode()


def main() -> None:
    layers = [decode_layer(i) for i in range(5)]
    grid = [[0 for _ in range(N)] for _ in range(N)]
    for layer in layers:
        for y in range(N):
            for x in range(N):
                grid[y][x] |= layer[y][x]
    codewords = extract_codewords(grid)
    data, ecc = codewords[:19], codewords[19:]
    assert rs_ecc(data, 7) == ecc
    print(f"SEKAI{{{decode_qr_byte_payload(data)}}}")


if __name__ == "__main__":
    main()
```

## Flag + lesson

`SEKAI{clankedormiscgod}`

The challenge author split a single QR v1 symbol into five "ambient trace" bitmap layers inside
the decompiled APK, stripping function patterns so no QR scanner can read any individual layer
or even their raw union. The key insight is that QR function patterns are deterministic from the
version number alone — an analyst who knows the symbol is QR v1, $21 \times 21$, can reconstruct
the full module grid from the data-module OR and validate correctness via the built-in
Reed-Solomon ECC without ever running the app.

**Reusable lesson:** when reversing Android apps, look for drawing routines that are never
reachable through normal UI flows (`ambient_trace` DataStore gating); obfuscated byte arrays
near bitmap drawing code are a strong signal for steganographic payloads. Java 32-bit integer
overflow (silent wrap-around) must be emulated explicitly in Python with `& 0xFFFFFFFF` —
missing this produces wrong masks and garbage output. QR Reed-Solomon ECC provides a
self-validating oracle: once the correct mask pattern and ECC level are chosen, the check
passes with zero errors.
