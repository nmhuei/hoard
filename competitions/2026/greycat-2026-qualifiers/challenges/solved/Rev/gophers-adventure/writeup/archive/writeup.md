# Gopher's Adventure!  (Rev — 324)

**Flag:** `grey{G0pHeR_g0e5_oN_4N_4dv3ntur3!XDDDD}`

> **Fully solved by GPT-5.5 Thinking.** The full reverse-engineering of the WASM
> and the flag derivation below were produced by GPT-5.5 Thinking, then
> reproduced end-to-end against the binary: every constant is extracted directly
> from `main.wasm` and the flag is recovered byte-for-byte.

## 1. Solve script
`solve/` (all paths relative to the challenge folder; the only input is
`handout/main.wasm`):

- `solve/extract_constants.py` — **step 1**: parses `main.wasm`'s data section into
  a flat linear-memory image, dereferences the five Go slice headers, and dumps
  the raw cipher constants. Its output is checked in as `solve/constants.txt`
  (the magic coords, seed key, 39-byte ciphertext, and both full 256-byte
  S-boxes — each confirmed a valid permutation), so every value the writeup
  cites is a reproducible artifact, not a magic number.
  ```bash
  python3 solve/extract_constants.py > solve/constants.txt
  ```
- `solve/solve.py` — **step 2 (primary)**: same parse, then reproduces the key
  derivation + XOR decrypt and prints the flag. Pure static recovery — the game
  is never played.
  ```bash
  python3 solve/solve.py            # defaults to ../handout/main.wasm
  ```
  Expected output:
  ```text
  magic X coords : ['0x100', '0x5555', '0x1234567', '0x67676767']
  seed key       : 9af46be32fff6e29a8fd3687274288b3
  ciphertext     : c561e742fc4411794c28ba19943a5628fd7ccc64b34d7e3d603bdb28877f412e834bc67fc3475c (39 bytes)
  derived key    : a213823b87032109044de846f30a331d
  FLAG           : grey{G0pHeR_g0e5_oN_4N_4dv3ntur3!XDDDD}
  ```
- Supporting artifacts: `solve/constants.txt` (extracted constants + the two full
  S-boxes), `solve/symbols.txt` (the relevant Go symbols pulled from the binary),
  `solve/FLAG.txt` (the recovered flag).

## 2. TL;DR — vulnerability & solution
The page is just a loader (`wasm_exec.js` + `WebAssembly.instantiateStreaming(fetch("main.wasm"))`);
the whole challenge is the Go/ebiten WASM binary. The flag is **computed at
runtime** — there is no literal flag string in the binary, so grepping fails.
`main.(*Game).Update` runs every frame, reads the player's integer X position,
and watches for four hard-coded "magic" X coordinates `[0x100, 0x5555,
0x1234567, 0x67676767]`. Each magic coordinate's four little-endian bytes fill
four slots of a 16-byte key via a **double-substitution**
`key[i] = sboxB[ seed[i] ^ sboxA[x_byte] ]`. When X reaches the final magic
value `0x67676767`, `main.rewngfvskjd` is called and **XOR-decrypts** a 39-byte
ciphertext against the derived key (`flag[i] = ct[i] ^ key[i % 16]`). Because
every input is a static constant in the wasm data section, the flag is
recoverable without ever running the game.

## 3. Model & time
**Fully solved by GPT-5.5 Thinking.** The reverse-engineering of the WASM —
locating `main.(*Game).Update` / `main.rewngfvskjd`, identifying the magic-X
gate, the seed key, the two S-boxes, and the XOR blob, and reconstructing the
derivation — was done by GPT-5.5 Thinking. Local reproduction/verification took
~15 minutes: re-fetch `main.wasm` from the live service, independently parse the
data segments, and confirm the derived key `a213823b…331d` and the flag
byte-for-byte. **Verified (2026-05-31):** `solve/solve.py` reproduces the flag
from the handout `main.wasm`; both S-boxes were confirmed to be valid 256-byte
permutations, and the 39-byte XOR output is fully printable ASCII in `grey{...}`
form — i.e. the cipher constants are real, not guessed.

## 4. Steering / prompts (chain-of-thought)
High-level steering that mattered:
- "The HTML is only a loader — the challenge is `main.wasm` (a Go/ebiten WASM game)."
- "Grep the symbols: `main.(*Game).Update` checks state every frame; `main.rewngfvskjd` is the decryptor."
- "`Update` compares the player's integer X against a static list of magic coordinates."
- "Each magic coordinate's little-endian bytes index a double-sbox to build a 16-byte key."
- "The final coordinate triggers `rewngfvskjd`, which XORs a 39-byte blob with that key — decrypt it."

No game-play or instrumentation is required for reproduction — `solve/solve.py`
performs the full derivation from the binary's data section.

---

### Recovered static analysis

**Layout in wasm linear memory.** The five constants are reached through Go
slice headers (`{ptr, len, cap}`); the script reads the headers and then the
pointed-to bytes:

```text
slice header @ 7395440 -> []uint64 magic coords : 0x100, 0x5555, 0x1234567, 0x67676767
slice header @ 7395472 -> []byte   seed key (16) : 9a f4 6b e3 2f ff 6e 29 a8 fd 36 87 27 42 88 b3
slice header @ 7395504 -> []byte   ciphertext(39): c5 61 e7 42 fc 44 11 79 4c 28 ba 19 94 3a 56 28
                                                     fd 7c cc 64 b3 4d 7e 3d 60 3b db 28 87 7f 41 2e
                                                     83 4b c6 7f c3 47 5c
slice header @ 7395568 -> []byte   sbox A (256)  : permutation of 0..255
slice header @ 7395600 -> []byte   sbox B (256)  : permutation of 0..255
```

**Key derivation** (four magic coords x four LE bytes -> 16 key bytes):

```python
key = bytearray(16)
for block_index, x in enumerate(targets):          # 0x100, 0x5555, 0x1234567, 0x67676767
    for j in range(4):
        ki = block_index*4 + j
        key[ki] = sboxB[ seed[ki] ^ sboxA[x & 0xff] ]
        x >>= 8
# -> a2 13 82 3b 87 03 21 09 04 4d e8 46 f3 0a 33 1d
```

**Decryption** (`main.rewngfvskjd`, repeating-key XOR):

```python
flag = bytes(ct[i] ^ key[i % 16] for i in range(39))
# -> grey{G0pHeR_g0e5_oN_4N_4dv3ntur3!XDDDD}
```

Both S-boxes being clean 0..255 permutations and the XOR output being a
perfectly-formed 39-byte printable `grey{...}` string confirm the constants and
algorithm are correct — the flag is recovered, not brute-forced.

### Key symbols
```text
main.(*Game).Update                                  - per-frame state check; magic-X gate
main.rewngfvskjd                                     - XOR decryptor (called at x == 0x67676767)
gopher_adventure/internal/entities.(*Player).GetX    - source of the player X coordinate
```
