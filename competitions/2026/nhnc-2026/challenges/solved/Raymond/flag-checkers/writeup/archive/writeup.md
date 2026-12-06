# Flag Checkers — Raymond (289 pts)

**Flag:** `NHNC{2b06cc91a6d35aa24e886394ab574e1c4b4f9eed7ad6d7aca7a3228a39cf318f0a3c523a72263b0995f6417f3b5fd56443d482fbd9b430a578c4038a451028b9}`

## Challenge

> Run `echo -n "NHNC{...}" | ./flag_checkers` to check your flag, don't include `\n`.

No network service — a single handout binary, `flag_checkers`, read the candidate
flag from stdin (no trailing newline) and printed `Correct` or `Wrong`. Category
"Raymond" (No Hack No CTF 2026, organiser-defined category label); discipline:
reverse engineering.

## Recon

`file`/static triage on `handout/flag_checkers`: a **statically-linked, stripped
x86-64 ELF**. No dynamic symbols, no libc imports — entry jumps straight into
`.text` at `0x401000` and the binary makes raw syscalls directly (`mmap`, `fork`,
`futex`, `read`, `write`, `exit`) rather than calling libc wrappers. That rules out
the usual "hook `strcmp`" shortcut and any symbol-name-driven understanding —
everything has to be read from the disassembly and the constant data in `.data`.

Behavioral triage in the sandbox (`sandbox/box`, per HARD RULE #2 — never run
untrusted challenge binaries on the host):

```
$ printf '%s' 'NHNC{wrong_flag_probe_zzz}' | ./flag_checkers
Wrong
$ printf '%s' '<claimed-flag>' | ./flag_checkers
Correct
```

This confirms the checker genuinely discriminates (not a hardcoded "always
Correct" trap) — worth checking early, since some challenges plant a decoy
"always succeeds" fast path to bait a fake local win (see workspace rule P7).

## Vulnerability / key insight

This is not a bug to exploit — it's a **reversible, purely-arithmetic flag
checker**, and the whole challenge is recovering the input from a hardcoded
target through a custom, deterministic block cipher. The general technique is:
*any checker that only compares a fixed function of your input against a
constant is invertible if the function itself is invertible* — you don't need
to brute force or guess; you extract the constants, model the transform, and
run it backwards.

Two things obscure that this is "just" an invertible transform:

1. **A self-modifying, RWX scratch VM.** The binary `mmap`s a
   `PROT_READ|PROT_WRITE|PROT_EXEC` region at the fixed address `0x30000000`,
   decrypts an 11-byte "sbox" stub (XOR-0x5a from `0x402038`) into it at
   `0x30001000`, and calls through that stub for every S-box substitution. The
   stub itself is trivial (`call [0x30000020]; rol eax, imm8; ret`) — the
   obfuscation is in *hiding* that it's a table lookup + rotate, not in making
   the operation itself hard to invert.
2. **Fork/futex "anti-debug".** The binary `fork()`s twice, giving three
   cooperating processes roles `0/1/2` in shared `.bss`, and has each process
   only execute the global-index iterations where `index % 3 == role`,
   synchronizing through a `futex` on the shared mmap. This defeats naive
   single-process instruction tracing/breakpointing but changes **nothing**
   about the math: the global index `r14` runs `0..254` deterministically
   regardless of which of the three processes executes which slice. Recognizing
   "the fork just partitions a for-loop across workers" lets you ignore it
   entirely and reason about the single-threaded equivalent.

### The actual cipher

Once the self-modification and fork are seen through, the core is a
**CBC-chained 15-round Feistel network over 17 8-byte blocks** (17 × 8 = `0x88`
= 136 bytes — matching the checker's `0x88`-byte compare and the observed
134-byte flag zero-padded to a block boundary).

State chains block-to-block (`S`, the CBC-style feedback), IV
`0x0F1E2D3C4B5A6978`:

For block `rbp` in `0..16`:
$$x = \mathrm{int}_{\text{BE}}(\text{input}[8\,rbp : 8\,rbp+8]) \oplus S$$
$$(\mathrm{lo}, \mathrm{hi}) = (x \bmod 2^{32},\ x \gg 32)$$

Then 15 Feistel rounds ($r = 0..14$):
$$\mathrm{ebx}_r = \mathrm{table6}[r \bmod 6] \oplus \big((r+1)\cdot \mathtt{0x9E3779B9} \bmod 2^{32}\big)$$
$$F_r(\mathrm{lo}) = \mathrm{rol}_{32}\big(\mathrm{sbox}_{\,\mathrm{idx}(r)}(\mathrm{lo} \oplus \mathrm{ebx}_r),\ \mathrm{rot}(r)\big)$$
$$(\mathrm{lo}, \mathrm{hi}) \leftarrow (\mathrm{hi} \oplus F_r(\mathrm{lo}),\ \mathrm{lo})$$

where `idx(r) = (r*3+1) & 3` (which of four 256-byte S-box tables) and
`rot(r) = ((r*7+3) % 31) + 1` (the ROL amount) — both re-derived each round by
a small "round configurator" routine that patches the self-modifying stub.
`table6 = [0xA5A5F00D, 0x1337BEEF, 0x0BADC0DE, 0xFACEB00C, 0xDEADC0DE, 0x8BADF00D]`
(itself only visible after XOR-ing the stored bytes with `0xA5A5A5A5` — a light
constant-obfuscation layer, not a real barrier).

At the end of a block:
$$S_{\text{new}} = \mathrm{lo} \mid (\mathrm{hi} \ll 32), \qquad \text{output}[rbp] = S_{\text{new}}$$

and `S ← S_new` feeds into the next block (the CBC chaining).

Finally, `output` (136 bytes) is compared byte-for-byte (OR-accumulated XOR,
i.e. "any mismatch anywhere sets a nonzero flag") against a hardcoded 136-byte
target sitting in `.data` at `0x402480`. Zero accumulator → print `Correct`.

### The RE gotcha: the "double byteswap" store

The code that writes each block's output does `bswap(S_new)` and then stores
the *result* as a little-endian 64-bit store. Two byte-reversals compose to
"write `S_new`'s bytes in big-endian order" — i.e. the net effect is
`output[rbp] = S_new.to_bytes(8, 'big')`. It's tempting (and wrong) to model
the store as a single `bswap` (i.e. as if the disassembly literally said
"reverse the bytes once"); doing so byte-reverses every 8-byte block of the
recovered plaintext and produces garbage instead of the flag. Catching that the
apparent single bswap in the disassembly is paired with an implicit
little-endian store — and that the two together net out to big-endian
serialization — was the actual unlock. **Lesson: when a binary does an
explicit byte-swap right before a raw memory store, always check what
endianness the store instruction itself implies; don't assume "bswap present"
means "the output is byte-reversed from the natural CPU representation."**

## Exploitation

Because every stage of the transform (S-box substitution, rotate, XOR,
Feistel swap) is trivially invertible, and because all the round constants
(`table6`, the four S-box tables, the rotate/index schedules) and the
136-byte target are **static data baked into the binary** — nothing depends on
runtime execution — the whole thing can be recovered by:

1. **Extract constants directly from `.data`** by mapping virtual addresses to
   file offsets (`.data`: file offset `0x2000` ↔ vaddr `0x402000`): the 6-word
   `table6` (XOR `0xA5A5A5A5`), the four 256-byte S-box tables, and the
   136-byte target.
2. **Reimplement the forward transform** in Python (`encrypt()`) purely as a
   sanity/round-trip check.
3. **Invert it block-by-block**, running the 15 Feistel rounds in *reverse*
   order (`14 → 0`) per block, and undoing the CBC XOR-with-previous-state at
   each block boundary, working from `rbp = 0` forward using the *known* IV
   (the CBC chain only requires the previous block's *output*, which is the
   known target — not the previous block's plaintext).
4. **Round-trip assert**: re-run the forward transform on the recovered
   136-byte preimage and assert it reproduces the target exactly — this is
   the correctness proof that the model (and the endianness fix above) is
   right, without ever running the binary itself.
5. Strip the trailing zero-padding (the checker's input buffer is
   zero-filled by `mmap` before the flag is read in, so the last 2 bytes of
   the 136-byte block are `0x00 0x00` padding past the 134-byte flag) to get
   the ASCII flag.

```python
#!/usr/bin/env python3
"""
flag_checkers (NHNC 2026, Raymond, 289pts) — independent static recovery.
Reads the constants + target straight out of the handout binary's .data
section; never executes the binary.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "..", "..", "..", "handout", "flag_checkers")
data = open(BIN, "rb").read()

def rd(vaddr, n):
    off = 0x2000 + (vaddr - 0x402000)   # .data: paddr 0x2000 <-> vaddr 0x402000
    return data[off:off+n]

MASK = 0xFFFFFFFF
GOLDEN = 0x9E3779B9
IV = 0x0F1E2D3C4B5A6978

def rol32(v, r):
    r &= 31
    v &= MASK
    return ((v << r) | (v >> (32 - r))) & MASK if r else v

table6 = [struct.unpack("<I", rd(0x402020 + i*4, 4)[0:4])[0] ^ 0xA5A5A5A5 for i in range(6)]
sbox = [rd(0x402080 + k*0x100, 0x100) for k in range(4)]
target = rd(0x402480, 0x88)

def idx(r):  return (r*3 + 1) & 3
def rot(r):  return ((r*7 + 3) % 31) + 1

def sub(v, k):
    S = sbox[k]
    return (S[v & 0xff] | (S[(v >> 8) & 0xff] << 8) |
            (S[(v >> 16) & 0xff] << 16) | (S[(v >> 24) & 0xff] << 24)) & MASK

def F(lo, r):
    ebx = (table6[r % 6] ^ ((r + 1) * GOLDEN & MASK)) & MASK
    t = (lo ^ ebx) & MASK
    return rol32(sub(t, idx(r)), rot(r))

def encrypt(inp):
    out = bytearray(136)
    S = IV
    for rbp in range(17):
        x = int.from_bytes(inp[8*rbp:8*rbp+8], "big") ^ S
        lo, hi = x & MASK, (x >> 32) & MASK
        for r in range(15):
            lo, hi = (hi ^ F(lo, r)) & MASK, lo
        S = (lo | (hi << 32)) & 0xFFFFFFFFFFFFFFFF
        out[8*rbp:8*rbp+8] = S.to_bytes(8, "big")   # bswap(S) as LE store == BE serialize
    return bytes(out)

def decrypt(tgt):
    inp = bytearray(136)
    S = IV
    for rbp in range(17):
        Snew = int.from_bytes(tgt[8*rbp:8*rbp+8], "big")
        lo, hi = Snew & MASK, (Snew >> 32) & MASK
        for r in range(14, -1, -1):
            old_lo = hi
            old_hi = (lo ^ F(old_lo, r)) & MASK
            lo, hi = old_lo, old_hi
        x = (lo | (hi << 32)) & 0xFFFFFFFFFFFFFFFF
        inp[8*rbp:8*rbp+8] = (x ^ S).to_bytes(8, "big")
        S = Snew
    return bytes(inp)

def main():
    recovered = decrypt(target)
    assert encrypt(recovered) == target, "forward/inverse mismatch"
    flag = recovered.rstrip(b"\x00")
    print("flag:", flag.decode())

if __name__ == "__main__":
    main()
```

Full annotated script (with docstring math walkthrough): `writeup/submission/solve/solve.py`.

## Flag + lesson

`NHNC{2b06cc91a6d35aa24e886394ab574e1c4b4f9eed7ad6d7aca7a3228a39cf318f0a3c523a72263b0995f6417f3b5fd56443d482fbd9b430a578c4038a451028b9}`

It worked because every layer of obfuscation in this binary — the self-modifying
S-box stub, the XOR-masked constant tables, the fork/futex multi-process
split — changed *how hard it was to read*, not *whether the underlying math was
invertible*. Once the transform was identified as a CBC-chained Feistel network
over fixed, extractable round constants and a fixed target, the entire flag
followed from pure arithmetic inversion with zero need to run the binary, brute
force, or guess. The reusable lesson: for "checker" reversing challenges, always
ask first whether the compare target is a **constant** and the transform is
**invertible** — if so, the fastest path is almost never dynamic
tracing/patching, it's static constant extraction + a from-scratch reimplementation
run backwards, with a forward round-trip assert as the correctness proof.
