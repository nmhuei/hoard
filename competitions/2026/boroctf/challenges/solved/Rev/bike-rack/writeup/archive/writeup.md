# Bike Rack · Rev · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{R@nd00M_YZ42u%ym}`

## Challenge

> OH NO!!! You forgot the PIN for your bike lock. Analyze the lock and figure out how to break it.

Handout: single ELF binary `chal`. No remote service — pure offline rev.

## Recon

`file chal` → 64-bit PIE ELF, stripped (no symbol names). One real function beyond CRT boilerplate: `FUN_00101229` at `0x1229` (dispatched from `entry` via `__libc_start_main`). Headless Ghidra decompile (`sandbox/box` + `toolkit/ghidra_scripts/DecompileAll.java`) produced clean C pseudocode in one pass.

The binary has no password-comparison and no "correct/wrong" branch — it is a **pure encoder**: you give it a PIN and it prints a transformed string. The puzzle is: (a) reverse-engineer the transform and (b) find the intended PIN that produces the flag.

## Vulnerability / key insight

Two key observations, both from the decompile:

**1. The correct PIN is built at startup, not hard-coded in the input prompt.**
`main` calls:
```c
memmove(&DAT_00104120, s_50185873..._00104128, sVar1 - 7);
strncat(&DAT_00104120, "187773102385...", 0xb);
```
This performs a shift-left-by-8 on a long number-string `s2`, then appends the first 11 characters of a second string `s1`. The result sitting in `.bss` is the correct PIN — it is never compared with `stdin`; it is there solely so the encoder, run on the "right" PIN, produces the flag. This is a common CTF misdirection: data that looks like a secret comparison is actually a seed/template for constructing the answer.

**2. The encoder is a running-sum index into a fixed charset.**
```c
// compression step: keep every 4th character
comp[i] = input[i*4]

// encode: running counter c, emit charset[c-1] for each compressed char
c += compressed[i] - 0x30   // digit value of compressed char (treating it as decimal)
putchar(charset[c - 1])
```
The 152-byte charset at `0x4020` is a fixed string. Because $c$ only increases, the walk through the charset is strictly forward — the output chars come from monotonically increasing positions. Knowing the charset and the PIN lets you reconstruct the flag with a few lines of Python.

**General technique:** when a stripped binary has no conditional branch between "right" and "wrong" input paths, look for data that is constructed or transformed at startup — it is likely the intended input, not a decoy. Always look for startup memmove/strncat patterns on static data before concluding the PIN is unknown.

## Exploitation

### Step 1 — Decompile in sandbox

```bash
sandbox/box competitions/boroctf/challenges/Rev/bike-rack
# inside container:
toolkit/ghidra_headless chal    # runs DecompileAll.java, writes decomp.c
```

Reading the Ghidra output for `FUN_00101229` reveals the three phases: startup PIN construction → `fgets` → compression → encode → `putchar`.

### Step 2 — Reconstruct the PIN

From the decompile:
- `s2 = "1927591750185873109357128735:912357132509713257561029375701027357361:2179327561242142098:980985641877731:238"`
- `s1 = "187773102385012356629012836224235219768597857"`
- `memmove(&DAT_00104120, s2+8, len(s2)-7)` — shifts s2 left by 8 bytes, keeps 101 bytes
- `strncat(result, s1, 11)` — appends first 11 chars of s1

```python
s1 = "187773102385012356629012836224235219768597857"
s2 = "1927591750185873109357128735:912357132509713257561029375701027357361:2179327561242142098:980985641877731:238"
pin = s2[8:][:len(s2)-7] + s1[:11]
# -> "50185873109357128735:912357132509713257561029375701027357361:2179327561242142098:980985641877731:23818777310238"
```

### Step 3 — Reproduce the encoder

```python
CS = ("AweQbLpMnorTyUioZxcvbnmCQwertyuioTqwFer{TyUiopasRd@fghjknLzXcvbnmd"
      "Qwerty0u0IopasdMFghjklzxc_VbnmqwerYCvbnZMqw4e2RtyuiopasuFghjklzx%"
      "SdfyGhjklzmNbmqwerty}")

def enc(inp):
    comp = inp[0::4]          # every 4th char
    s = 0; out = []
    for ch in comp:
        s += ord(ch) - 0x30   # treat char as decimal digit offset
        idx = s - 1
        out.append(CS[idx] if 0 <= idx < len(CS) else '\0')
    return ''.join(out)

print(enc(pin).rstrip('\0'))  # -> boroCTF{R@nd00M_YZ42u%ym}
```

### Step 4 — Verify in sandbox

```bash
echo "50185873109357128735:912357132509713257561029375701027357361:2179327561242142098:980985641877731:23818777310238" \
    > /tmp/pin.txt
./handout/chal < /tmp/pin.txt > /tmp/out.txt
# /tmp/out.txt contains: PIN: boroCTF{R@nd00M_YZ42u%ym}
```

(Inline pipe/`od` display was flaky due to a tool-output truncation quirk; file-redirected output showed the flag cleanly.)

## Flag & lesson

```
boroCTF{R@nd00M_YZ42u%ym}
```

**Why it worked:** the binary contains the correct PIN *implicitly* — encoded in startup `memmove`/`strncat` operations on static strings. There is no wrong-input branch; the flag is whatever the encoder emits for the right PIN. Reproducing the encoder in Python + reconstructing the PIN from the startup ops gives the flag without touching a debugger.

**Lesson:** in stripped rev challenges with no win/lose branch, look for data-construction patterns at startup (memmove shifts, strncat appends) — the "correct" input may be built right there in `.text`, waiting to be read.
