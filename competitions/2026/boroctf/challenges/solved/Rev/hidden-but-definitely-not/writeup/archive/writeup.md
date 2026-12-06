# Hidden but definitely not · Rev · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{I_H8_M@7ing_StR1ng5_cHals}`

## Challenge

> The most trite challenge concept.

Offline only — a single ELF binary `password_protected` (14.1 KB, x86-64 Linux) is provided. No remote service.

## Recon

`file password_protected` → 64-bit ELF, not stripped.

Disassembling `main` (at `0x1229`) reveals two independent mechanisms:

1. **Password check** — the binary builds a password string on the stack (`Rate5Stars`), then appends `BecauseGreatChallenge` to it using three `movabs` writes, producing the full expected password `Rate5StarsBecauseGreatChallenge`. The user's input (via `fgets`, newline-stripped with `strcspn`) is compared with `strcmp`.

2. **XOR-encoded flag** — 34 flag bytes are written one-by-one onto the stack (at `[rbp-0x1a0]` through `[rbp-0x185]`) as individual `mov BYTE PTR` immediates. On a correct password, the binary loops over those bytes, XORs each with `0x7`, and calls `putchar` to print the result.

Neither the password nor the flag appears in the binary's `.rodata` — both are constructed at runtime on the stack, so `strings` returns nothing useful. The encrypted flag bytes in the disasm are:

```
65 68 75 68 44 53 41 7c 4e 58 4f 3f 58 4a 47 30
6e 69 60 58 54 73 55 36 69 60 32 58 64 4f 66 6b
74 7a
```

## Vulnerability / key insight

The "hidden" data in this challenge is hidden **not** in `.rodata` but in the instruction stream itself — every byte of the password and the encoded flag is a literal operand in a `mov BYTE PTR [rbp-N], imm8` instruction. This defeats `strings` and any section-dump approach, but is fully visible in disassembly.

Two general lessons:

1. **When `strings` fails, disassemble.** Static data built byte-by-byte in the prologue is a classic obfuscation — the values are still plaintext, just fragmented across many instructions.
2. **Single-byte XOR is trivially invertible offline.** You do not need to run the binary at all: extract the 34 immediates from the disasm, XOR each with `0x7`, and you have the flag. The XOR loop in the binary is a red herring for anyone who thinks they need the correct password first.

## Exploitation

### Step 1 — Identify the flag-encoding loop

In the disasm, the loop at `0x14ba–0x1503`:
- Loads `[rbp-0x1a0 + i]` → `eax`
- `xor eax, 0x7`
- Calls `putchar`

The array starts at `[rbp-0x1a0]` and the 34 immediates are loaded at `0x1248–0x132f`.

### Step 2 — Extract the encoded bytes

Reading each `mov BYTE PTR [rbp-N], imm8` in order:

```python
encoded = [
    0x65, 0x68, 0x75, 0x68, 0x44, 0x53, 0x41, 0x7c,
    0x4e, 0x58, 0x4f, 0x3f, 0x58, 0x4a, 0x47, 0x30,
    0x6e, 0x69, 0x60, 0x58, 0x54, 0x73, 0x55, 0x36,
    0x69, 0x60, 0x32, 0x58, 0x64, 0x4f, 0x66, 0x6b,
    0x74, 0x7a,
]
```

### Step 3 — Invert the XOR offline

```python
decoded = bytes([b ^ 0x7 for b in encoded])
print(decoded.decode())
# -> boroCTF{I_H8_M@7ing_StR1ng5_cHals}
```

No need to run the binary or discover the password.

### (Optional) Step 4 — Recover the password for confirmation

The password is constructed at `0x1336–0x134c` from `movabs` immediates:

```python
import struct
# movabs rax, 0x6174533565746152  ->  'Rate5Sta' (little-endian)
# mov edx, 0x7372                 ->  'rs'
part1 = struct.pack('<Q', 0x6174533565746152)  # b'Rate5Sta'
part2 = struct.pack('<I', 0x7372)              # b'rs\x00\x00'
password_base = (part1 + part2).rstrip(b'\x00').decode()
# -> 'Rate5Stars'
```

Then the binary calls `strlen` on `Rate5Stars`, moves the pointer to the end, and writes `BecauseGreatChallenge` via three `movabs` (with 2-byte overlap at offset 14):

```python
buf = bytearray(30)
buf[0:8]  = struct.pack('<Q', 0x4765737561636542)  # 'BecauseG'
buf[8:16] = struct.pack('<Q', 0x6c61684374616572)  # 'reatChal'
buf[14:21] = struct.pack('<Q', 0x65676e656c6c61)[:7]  # 'allenge'
appended = buf[:21].rstrip(b'\x00').decode()
# -> 'BecauseGreatChallenge'
full_password = password_base + appended
# -> 'Rate5StarsBecauseGreatChallenge'
```

### Final solve script

```python
# solve.py — offline XOR decode, no binary execution needed
encoded = [
    0x65, 0x68, 0x75, 0x68, 0x44, 0x53, 0x41, 0x7c,
    0x4e, 0x58, 0x4f, 0x3f, 0x58, 0x4a, 0x47, 0x30,
    0x6e, 0x69, 0x60, 0x58, 0x54, 0x73, 0x55, 0x36,
    0x69, 0x60, 0x32, 0x58, 0x64, 0x4f, 0x66, 0x6b,
    0x74, 0x7a,
]
flag = bytes([b ^ 0x7 for b in encoded]).decode()
print(flag)
# boroCTF{I_H8_M@7ing_StR1ng5_cHals}
```

## Flag & lesson

```
boroCTF{I_H8_M@7ing_StR1ng5_cHals}
```

The whole challenge collapses once you notice the data is hidden in instruction immediates rather than in section data. For rev warmups that defeat `strings`: disassemble the prologue, look for `mov BYTE PTR [rbp-N], imm8` patterns that build a buffer byte-by-byte — that is the "real" data. Pair this with identifying any reversible transform in the output loop (here: XOR with `0x7`) and invert it statically — no binary execution required.
