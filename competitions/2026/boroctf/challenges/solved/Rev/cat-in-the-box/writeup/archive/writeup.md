# Cat in the ... Box? · Rev · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{lEts_gO_B3y0nd_b1nar1e$}`

## Challenge

> We love cats over here at boroCTF. We feel like we have a hidden connection to them.

Offline Rev challenge. Single handout binary: `cat` (14.5 KB, x86-64 ELF).

The title is a double pun: *Schrödinger's cat-in-a-box* (the flag is hidden until you look) plus *catbox.moe*, the file-hosting site the binary silently phones home to.

## Recon

```
file cat
# ELF 64-bit LSB pie executable, x86-64, dynamically linked, stripped
```

Stripped, PIE, no symbols. `strings cat` shows some interesting strings but no obvious flag or URL. Running the binary causes a segfault — the segfault is **intentional** (see below).

Static analysis in Ghidra (headless, inside the Docker sandbox) reveals two key components:

1. **`FUN_00101309` (real main)** — scans an index $i$ from 0 to 0x31, looking for the first $i$ satisfying:
   $$i \bmod 14 = 1 \quad \text{AND} \quad i \bmod 3 = 2$$
   This resolves to $i = 29$ (CRT solution: $i \equiv 29 \pmod{42}$). It then calls `connect()` with `PTR_table[29]` as its argument.

2. **Overridden `connect()`** — the binary **interposes** on libc's `connect()` via the PLT/GOT; the *real* flag logic lives in this override, not in `main`. It:
   - XORs a 25-byte blob at `.rodata 0x2010` with the selected key to recover a URL prefix.
   - XORs a 4-byte blob at `.rodata 0x2029` with the same key to recover a URL suffix.
   - Assembles the full URL: `prefix + key + suffix`.
   - Shells out: `curl -s -o <tmpfile> "<url>"`, reads two lines, prints them.
   - Then intentionally crashes (the hardcoded segfault the challenge description hints at).

The pointer table at `.data 0x4020` holds 50 password strings. These are **not** stored inline as bytes — they are populated by `R_X86_64_RELATIVE` relocations in `.rela.dyn`. The raw file bytes at offset 0x4020 are zeros; the actual virtual addresses (addends) live in the relocation table and must be resolved manually for static analysis.

## Vulnerability / key insight

The "flag" is stored externally on `catbox.moe`, and the binary constructs the URL at runtime via XOR obfuscation. The technique is:

- **Dynamic linker interposition** (`connect()` override via PLT): the challenge author hijacked a standard libc function to hide the real logic from naive disassembly of `main`.
- **`R_X86_64_RELATIVE` relocations for pointer arrays**: static analysis tools show zeros where the pointers live because the loader patches them at runtime. To read the actual string addresses statically, you must parse `.rela.dyn` and apply the addends yourself.
- **XOR obfuscation of the URL**: the 25-byte prefix (`https://files.catbox.moe/`) and 4-byte suffix (`.txt`) are XOR-encoded in `.rodata` using the selected password-table entry as the key, so neither URL nor key appear in `strings`.

The index-selection CRT gives key `"ymweyc"` (password-table entry 29), which is also the filename portion of the URL: `https://files.catbox.moe/ymweyc.txt`.

General lessons:
1. **Check for PLT/GOT interposition** — when `main` looks trivial but behaviour is surprising, look for overridden libc functions. In a stripped binary the override shows up as a local function that matches a libc signature.
2. **Always parse `.rela.dyn` for pointer arrays in stripped PIE** — dynamic relocations are applied by the loader and are invisible in raw bytes; `pyelftools` makes this straightforward.
3. **XOR-encoded strings in `.rodata`** — if `strings` finds no URL but the binary communicates over the network, look for short constant-length byte arrays and try XOR against plausible key material nearby.

## Exploitation

The solve is **entirely static** — no need to run the binary (it segfaults anyway). The script:

1. Opens the ELF and builds a helper to read raw bytes at any virtual address.
2. Parses `.rela.dyn` to build a `{vaddr: addend}` map, resolving the pointer-table entries.
3. Looks up `PTR_table[29]` → reads the null-terminated key string `"ymweyc"`.
4. XOR-decodes the 25-byte prefix blob and 4-byte suffix blob using the key (cycling).
5. Prints the reconstructed URL: `https://files.catbox.moe/ymweyc.txt`.
6. The operator fetches the URL (or it can be `curl`d), which returns the flag.

```python
#!/usr/bin/env python3
"""Recover the catbox URL purely from static analysis of handout/cat.
Key = password-table[29]; XOR-decode .rodata blobs -> https://files.catbox.moe/<key>.txt
"""
from elftools.elf.elffile import ELFFile
import struct

f = open("../../handout/cat", "rb")
elf = ELFFile(f)

def raw(addr, ln):
    for s in elf.iter_sections():
        a = s['sh_addr']; sz = s['sh_size']
        if a and a <= addr < a + sz and s['sh_type'] != 'SHT_NOBITS':
            f.seek(s['sh_offset'] + (addr - a))
            return f.read(ln)

# R_X86_64_RELATIVE addends from .rela.dyn
relmap = {}
rd = elf.get_section_by_name('.rela.dyn')
d = rd.data()
for i in range(len(d) // 24):
    off, info, add = struct.unpack_from('<QQQ', d, i * 24)
    relmap[off] = add

ptr = 0x4020
addr29 = relmap[ptr + 29 * 8]
key = raw(addr29, 16).split(b'\x00')[0]

pre = bytes(raw(0x2010, 25)[i] ^ key[i % len(key)] for i in range(25))
suf = bytes(raw(0x2029, 4)[i]  ^ key[i % len(key)] for i in range(4))

print("key   :", key.decode())
print("URL   :", (pre + key + suf).decode())
```

Running this produces:

```
key   : ymweyc
URL   : https://files.catbox.moe/ymweyc.txt
```

Fetching that URL:

```
curl -s https://files.catbox.moe/ymweyc.txt
```

Response (the catbox file is a public static distribution, not an attack on any platform):

```
The cat wispers the flag to you ...
Segmentation fault (core dumped)

-----------------
SUPER SECRET AREA
-----------------
Yeah, I hardcoded the segfault.
Here's your real flag: boroCTF{lEts_gO_B3y0nd_b1nar1e$}
```

## Flag & lesson

```
boroCTF{lEts_gO_B3y0nd_b1nar1e$}
```

The challenge hid its flag behind three layers: (1) PLT interposition to conceal the real logic, (2) dynamic relocations to hide the pointer table, and (3) XOR-encoded URL fragments to prevent string extraction. Each layer falls to standard static analysis — parse the ELF structures directly rather than running the binary or relying on `strings` alone. The flag lives on an external public file host; reconstructing the URL statically (without executing anything untrusted) is both safe and sufficient.
