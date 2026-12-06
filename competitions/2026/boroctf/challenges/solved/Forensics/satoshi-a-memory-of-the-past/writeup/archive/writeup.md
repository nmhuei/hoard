# Satoshi: A Memory of The Past · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{s4t0sh1_1n_th3_c4ch3}`

## Challenge

> All these crimes. Its not him. His soul is gone. It took his soul and trapped it inside the cache. I still hear his pulse....
> Please don't lose his memory. I can't live without my beloved Satoshi.
>
> — Satoshi's wife, Yukiko Nakamuda

(Note: the flag is already wrapped in `boroCTF{}` when you find it.)

Offline only — no remote service. Handout: `Forgotten.zip` (3.1 KB).

## Recon

Unzipping `Forgotten.zip` yields a single ELF64 PIE binary `satoshi_pulse_v2`, not stripped.

The flavour text is full of deliberate hints:

- "cache" — FLUSH+RELOAD cache side-channel
- "pulse" — timing pulses (rdtsc)
- "memory" — memory-based side-channel

`objdump -d satoshi_pulse_v2` (no need for Ghidra — the binary is small and symbols are present) shows two functions: `main` and `demonic_logic`.

### `main` internals

- A 29-element integer buffer sits on the stack at offsets `rbp-0x200090` through `rbp-0x200020`. These are the hardcoded secret bytes.
- A loop-count variable at `rbp-0x2000b4` is initialised to `0x1d` (= 29), matching the buffer length.
- For each element `buf[i]`, the code computes `c = buf[i] ^ 0x42`.
- It then iterates bits 7 down to 0, performing a **FLUSH+RELOAD** timing measurement for each bit:
  - `clflush` evicts a cache line from a large (0x80000-int) array.
  - `rdtsc` / `mfence` / `rdtsc` brackets the reload to measure its latency.
  - **bit = 1** → slow path (evicted, cold cache); **bit = 0** → fast path (warm cache).
- The timing difference per bit is printed to stdout, leaking the bit sequence.

### `demonic_logic`

This function applies `imul 0x1337`, `xor 0xdeadbeef`, and a subtraction to the raw timing value — but this only perturbs the *magnitude* of the printed number. It does not alter the message bytes themselves or which path (fast/slow) is taken. It is pure misdirection.

## Vulnerability / Key Insight

The challenge simulates a **FLUSH+RELOAD cache side-channel** — a real microarchitectural attack used to leak cryptographic keys and other secrets by observing whether a memory access is served from cache (fast) or main memory (slow). The binary encodes each bit of a secret as a timing differential.

**However, the secret is also statically embedded in the binary.** The XOR mask is a single constant (`0x42`), and the 29 plaintext ciphertext integers are hardcoded values in `main`. No execution is needed at all — we can just:

1. Extract the 29 integer constants from the binary's disassembly.
2. XOR each with `0x42` to recover the plaintext byte.

General lesson: **before running a suspicious binary, always check whether the answer is recoverable purely statically.** Obfuscation-by-XOR-with-a-constant is trivially invertible ($c \oplus k \oplus k = c$), and hardcoded secrets in `.text` / stack initialisers are readable without execution. The elaborate side-channel machinery here is real-world flavour, but the static path bypasses it entirely.

## Exploitation

### Step 1 — Unzip the handout

```
unzip Forgotten.zip
# → satoshi_pulse_v2
file satoshi_pulse_v2
# → ELF 64-bit LSB pie executable, x86-64, dynamically linked, not stripped
```

### Step 2 — Disassemble and extract the buffer

```
objdump -d satoshi_pulse_v2| less
```

Inside `main`, the 29 `mov` instructions that initialise the stack buffer reveal these values (hex):

```
0x20 0x2d 0x30 0x2d 0x01 0x16 0x04 0x39 0x31 0x76
0x36 0x72 0x31 0x2a 0x73 0x1d 0x73 0x2c 0x1d 0x36
0x2a 0x71 0x1d 0x21 0x76 0x21 0x2a 0x71 0x3f
```

The loop count at `rbp-0x2000b4 = 0x1d` = 29 confirms this is the full message.

### Step 3 — XOR decode offline

Each byte is `buf[i] ^ 0x42`. The decode script:

```python
#!/usr/bin/env python3
# Static decode of satoshi_pulse_v2. main() stores a 29-int message buffer,
# XORs each int with 0x42, then leaks each bit via a FLUSH+RELOAD cache timing
# side-channel (bit=1 -> evict array -> slow reload; bit=0 -> fast). The plaintext
# char is simply buf[i] ^ 0x42. Loop count = 0x1d = 29 (var at rbp-0x2000b4).
vals = [0x20,0x2d,0x30,0x2d,0x01,0x16,0x04,0x39,0x31,0x76,0x36,0x72,0x31,
        0x2a,0x73,0x1d,0x73,0x2c,0x1d,0x36,0x2a,0x71,0x1d,0x21,0x76,0x21,
        0x2a,0x71,0x3f]
print("".join(chr(v ^ 0x42) for v in vals))
```

Running it:

```
python3 decode.py
boroCTF{s4t0sh1_1n_th3_c4ch3}
```

29 characters — matches the loop count exactly.

## Flag & Lesson

```
boroCTF{s4t0sh1_1n_th3_c4ch3}
```

**Why it worked:** the binary implements a genuine FLUSH+RELOAD leakage path, but the underlying secret is a hardcoded stack buffer XOR'd with a single constant. Static analysis (disassemble → extract constants → XOR offline) bypasses the entire side-channel theatrics. The `demonic_logic` function is a red herring that looks scary but only rescales timing magnitudes.

**General rule:** when a binary "leaks" data via timing, check first whether the *input* to the side-channel is itself hardcoded or recoverable without running the binary. If so, you can skip execution entirely and just decode offline — $\text{plaintext}_i = \text{buf}[i] \oplus k$.
