# Amazing · Rev · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{es4@pe_wA5_1nev!table}`

## Challenge

> "Escape is impossible unless you take the right step."

Offline challenge. A single Python file `challenge.py` (~4.7 KB) is provided — no binary, no server.

## Recon

`challenge.py` implements a 100×100 maze game with Minotaur-flavoured flavour text. The control loop runs at most 100 iterations:

1. The labyrinth's non-player cells are re-randomised each turn (`move_maze` seeds `random` with no argument, so walls shift unpredictably).
2. The player moves via `move_player` (North/South/East/West, exits the game on out-of-bounds).
3. `hope()` is called every turn. This is where the flag lives.

Key functions:

- `rsa_encrypt(data, modulus_length)` — the docstring claims it applies PKCS#1 padding, but the body is a plain **LCG keystream cipher**: `state = modulus_length & 0xFFFFFFFF`, then for each input byte: `state = (1103515245 * state + 12345) & 0xFFFFFFFF`, `stream_byte = (state >> 16) & 0xFF`, output `byte XOR stream_byte`. The "RSA" label is pure misdirection.
- `hope()` — computes a **seed** from the current player position, decrypts the embedded 526-byte `sequence` blob with the LCG keystream, and attempts `marshal.loads` on the result. If that succeeds and produces a code object, it wraps it in a `types.FunctionType` and calls it.

The seed formula is:

$$\text{mod} = \bigl(r \;\oplus\; (c + c)\bigr) \times r$$

where $(r, c)$ is the player position (row, column), both in $[0, 100)$.

## Vulnerability / key insight

**The challenge is a brute-force-the-seed rev problem hidden inside a fake maze.**

The "maze" is cosmetic — the flag is accessible from any position that yields a valid `marshal` code object when used as the LCG seed. Since the grid is $100 \times 100 = 10{,}000$ cells and the seed computation is $O(1)$ per cell, we can try every possible position offline without ever playing the game.

The key insight is that `marshal.loads` is Python-version-specific: code objects serialised by CPython 3.14 will typically only deserialise cleanly under 3.14. The embedded blob was produced under CPython 3.14, so the solve script must be run under the same version. (Under other Python 3.x versions, `marshal.loads` may either raise or produce a syntactically invalid object.)

Once you find the position that yields a valid `types.CodeType`, you don't need to understand the bytecode at all — the flag is sitting in `co_consts` as a base64-encoded string.

**General technique:** when a challenge decrypts/decodes a blob with a key derived from a small, bounded input space (here $10^4$ possibilities), brute the entire key space offline and use a validity oracle (here `marshal.loads` succeeding + `isinstance(…, types.CodeType)`) to identify the correct key. This is a standard "brute-the-seed" / "oracle-based key recovery" pattern.

## Exploitation

### Step 1 — Understand the decryption

Reading `rsa_encrypt` and `hope()` reveals:
- Seed: `mod = (player_pos[0] ^ (player_pos[1] + player_pos[1])) * player_pos[0]`
- Cipher: LCG with multiplier $1103515245$, addend $12345$, modulus $2^{32}$; keystream byte = bits 23–16 of each state word.
- Payload: 526-byte `sequence` blob XOR'd byte-by-byte with the keystream.
- Validation: `marshal.loads(decrypted_bytes)` must succeed and return a `types.CodeType`.

### Step 2 — Brute all 10,000 positions

```python
import marshal, types, base64

# (sequence blob omitted for brevity — copy verbatim from challenge.py / solve.py)

def rsa_encrypt(data, modulus_length):
    result = bytearray()
    state = modulus_length & 0xFFFFFFFF
    for byte in data:
        state = (1103515245 * state + 12345) & 0xFFFFFFFF
        stream_byte = (state >> 16) & 0xFF
        result.append(byte ^ stream_byte)
    return bytes(result)

size = 100
for r in range(size):
    for c in range(size):
        mod = (r ^ (c + c)) * r
        try:
            o = marshal.loads(rsa_encrypt(sequence, mod))
            if isinstance(o, types.CodeType):
                print(f"r={r} c={c} mod={mod} -> {o.co_name!r}")
                for k in o.co_consts:
                    if isinstance(k, str):
                        try:
                            print("FLAG:", base64.b64decode(k).decode())
                        except Exception:
                            pass
        except Exception:
            pass
```

Run under **CPython 3.14** (required — the blob is 3.14-marshalled):

```
position r=91 c=68 mod=19201 -> code object 'escape'
FLAG: boroCTF{es4@pe_wA5_1nev!table}
```

Exactly one position hits: $(r, c) = (91, 68)$, giving $\text{mod} = (91 \oplus 136) \times 91 = 211 \times 91 = 19201$.

The code object is named `escape` and holds the base64 constant `Ym9yb0NURntlczRAcGVfd0E1XzFuZXYhdGFibGV9`, which decodes to the flag.

### Final solve script

```python
#!/usr/bin/env python3
"""Amazing (BoroCTF Rev). The hope() func decrypts an embedded blob with an LCG
keystream seeded by mod = (r ^ (c+c)) * r (player position), then marshal-loads
it as a code object and runs it. Brute the position whose mod yields a valid
code object; its co_consts holds a base64-encoded flag.

Marshal format is Python-version specific: this blob was marshaled by Python 3.14
(loads cleanly under host CPython 3.14). The bytecode disassembles to garbage on
other versions, but the flag lives in co_consts as base64 regardless."""
import marshal, types, base64

sequence = b'#\xbb\xca\xa5u\xc15Z\xbd\xa8@\xfe"C+\xb0\xd50J\r6\xe8\xd5\'!g\x85D\xf74.Z\xfa0\x0fL%A\x1f\xebE\xd6+\x97U\x07\xdd\xe61s\xff\xc3\x9b\xe2\x84c\xc6\x88\xc3-rTX\xfd\x93x\xdap\xadk\xa2-U\xf7\xac\xfd\xa0gg\xfa\xe7\x83\xe5TS\x0c\x07r\xba!\xe7\xc4\tP\xb4\x11\xb4\x92\x00\xdf\xb3\xb2\x07X\r\xf8Q\xe6\x8b\xe7\xfe/\x9b_\'y\x03\x16 \x84\x8d\x19U\xbd\x88\xb2\x19\xd5\x82mX4h\xa4e\x9a\xb2\xe9d!\xea\x01o\xac\xf0\xf8\xba\xe3i\x81\xeb\xd6Gwe\xd6\xdc\xed\x85\x93*\x04\xd8?\xae\xa8\xca6N\xa1ZD-=U\xaf\xf0Etip\xb40\x98o$\xf1\xbb\x15j\xa6n\x8aNe\x99e)\xdco\x15A\x99!n\xe5\xafb\xe1L:\xa7\xde\xf5TP\x08\x186Rp\xfc\xd0\xf1\xb13ztX\xe7\xaa\x08\x12\xf5n\x05\r\xdbDA\x9e\xbf\x84\x0b|3>:\xb2 \xa2\x8b?n\x92\x82\xbe\xe38f\x8b\xbf\x00i\xc3!\x08\xc1\x1c\xcfc\xfe\x97L\xfaV\x0b\xb8\x9b\xa5\x91\x87\x92\xb6\x1a\xa85\x8eM\x7feZ\nb\xda\xfeJ\xa7\xf2#\x0c\x92\xd1M\xcf\xf3\x95\x94h\xff5CD\xc6\xa1\t\x07\x012\xfa+\xeb#\x80\xcfuLG\xfe\xe2.\xac\xbc|>K\xda\x9d\tR|g\x86\xcd\x94\xa9\xff\xfd\xfe\xc8\xe4C\xd2cG\x95\xa6Fi\xf5\xcb\x12\x13\xbd\xe4\x85\xd5\x9e\x8a\xeb\xcc\xd2\xbbU\x88e|\xe7\xa4\xa4\xa2\x14\xfe\xa7\x1d"\x086\x95\xa7\x06\xc6\x9a\xd2\x19\x11\xb7\xa3L\xc06\t\tE+\xe8g\x10\xd0\xc2a\xa6Q\\\xf9M\xf1qUg\xd7\xc3d\x11\x88\xc6\x989Z\xc3hn\x8c\xd6\x19U\x94\xbe\x84-\xb5\x07\x87\x1f\x162\xda\xef\xf1\xc47a\xe6G\x81\xaa\x12\x90\x02\xe0\x11 x\xedF\xfd\xbf\xe8\x9a\x8e\xf7-5F\xc3\x8e\xc7\xf7W_\x07\x0f\xb0m`\n\x81\xc2\xc5j\x1b\x05\xd1\xce\xe3\xc0+\xd3u\x16\x0c\xe5J\xa5k\xa2\x83\x80\xd8\x02\xd3\x90\x13*\x9c4\x1d\x05F#4\x1bS\x18#4\xe5\xaa\xf3\xd3Ncg\xd2$\x1f:\xb5C%{>\xc1]-\xf8\xa5\xb8\x83\x0c\xe9\x94~\xcc=T\xcc9\x9ak<\x00a\x8fJ\xf8s\x84\x18X\xdf\xd3\x1b\x00c\xe0Al\xddw\xa2\xaf\xb9\x86\x84'

def rsa_encrypt(data, modulus_length):
    result = bytearray()
    state = modulus_length & 0xFFFFFFFF
    for byte in data:
        state = (1103515245 * state + 12345) & 0xFFFFFFFF
        stream_byte = (state >> 16) & 0xFF
        result.append(byte ^ stream_byte)
    return bytes(result)

size = 100
for r in range(size):
    for c in range(size):
        mod = (r ^ (c + c)) * r
        try:
            o = marshal.loads(rsa_encrypt(sequence, mod))
            if isinstance(o, types.CodeType):
                print(f"position r={r} c={c} mod={mod} -> code object {o.co_name!r}")
                for k in o.co_consts:
                    if isinstance(k, str):
                        try:
                            print("FLAG:", base64.b64decode(k).decode())
                        except Exception:
                            pass
        except Exception:
            pass
```

Output:

```
position r=91 c=68 mod=19201 -> code object 'escape'
FLAG: boroCTF{es4@pe_wA5_1nev!table}
```

## Flag & lesson

```
boroCTF{es4@pe_wA5_1nev!table}
```

**Why it worked:** the game's win condition — reaching the position $(91, 68)$ — is computationally unreachable during normal play (the maze randomises each turn, walls appear with $\frac{1}{4}$ probability, and the labyrinth is enormous). But the brute-force over $10^4$ positions trivially finds it offline in under a second. The misdirection of calling the LCG a "RSA encryption" and styling the shell as a real interactive game are pure noise; the actual mechanism — LCG keystream, `marshal.loads` validity oracle — is transparent on a first code read.

**Lesson (general):** when a CTF challenge derives a decryption key from a bounded input space, always check whether brute-forcing the key space is feasible (here $10^4$, trivially so). Validity of `marshal.loads` is a clean, silent oracle (exceptions on bad input), making this a textbook oracle-based brute. Also: **Python's `marshal` format is version-specific** — if a marshal brute appears to produce garbage for every candidate, re-check which Python version the blob was produced under.
