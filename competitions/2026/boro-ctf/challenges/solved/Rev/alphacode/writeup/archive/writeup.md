# AlphaCode · Rev · 300 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{r3verse_by_guessncheck}`

## Challenge

> Can you decrypt the language and beat the gauntlet?

Remote: `nc po812e1n90q6.boroctf.com 58298`

## Recon

The handout is `challenge.zip` (975 B). On connecting to the remote, the server presents a two-option menu:

```
[1] Compile (submit a .ac program; the server runs it)
[2] Enter the gauntlet (submit a .ac program; graded against 3 fixed test cases)
```

Two sample `.ac` files were provided inside the zip: `helloworld.ac` (prints `Hello World!`) and `helloyou.ac` (reads one line of input and prints `Hello <input>!`). The file extension `.ac` and the challenge name "AlphaCode" signal a custom/esoteric programming language — the core task is to **reverse-engineer that language from the samples**, then write a correct program to pass the gauntlet.

## Vulnerability / key insight

### The AlphaCode language (esolang RE)

This is not a vulnerability challenge in the traditional sense. The challenge is an **esolang reverse-engineering problem**: you must infer the full semantics of an undocumented stack-based language by probing the remote oracle (option [1]) and reading the two sample programs.

Key observations extracted from oracle probing and the samples:

**1. Literal encoding — tokens map to characters.**
Every "string value" line is a space-separated sequence of 4-letter tokens. Each token encodes one character:

$$\text{char} = \operatorname{chr}\!\left(\sum_{i=1}^{4}(\text{letter}_i - \texttt{'a'}) + 32\right)$$

So `'a'` contributes 0, `'z'` contributes 25, giving values in $[0, 100]$. For example, `Hello` = `awzz atzz bzzz bzzz ezzz`:
- `H` (ASCII 72, val 40): `awzz` = 0+22+25+25 − wait, actually the token is greedy: pack the largest digits first, e.g. val=40 → digits [25,15,0,0] → `zpaa`. The encoder packs up to 4 digits summing to val, each in $[0,25]$.

**2. Variable declaration: `zm <var>`**
The next line is the literal value of that variable. Variables are single tokens.

**3. Stack operations:**

| Opcode | Effect |
|---|---|
| `zz di` + next-line `<var>` | Push the value of `<var>` onto the stack |
| `zz fr` | Duplicate the top of the stack (push a copy) |
| `zz fi` | Read one line of stdin; push it as a new "input slot" (last `fi` = most recent input) |
| `zz dx` | Walk backward one step in the input-read history (cyclically); sets the top = that prior input |
| `zz fo` | Print `join(stack) + "\n"`, then discard all but the top element |
| `ex` | Exit |

The opcode space was brute-forced by probing all two-letter pairs `aa`–`zz`; the valid set is exactly `{zm, zz, ex}` at line-start with sub-codes `di, fr, fi, dp, fo, dx`.

**4. The `dx` trick — accessing out-of-order inputs.**
After `fi fi fi` (reading three lines), the input history is `[in1, in2, in3]` with `in3` on top. `dx` walks backward cyclically:
- $1 \times \texttt{dx}$: top $\to$ `in2`
- $2 \times \texttt{dx}$: top $\to$ `in1`
- $3 \times \texttt{dx}$: top $\to$ `in3` (wrap)

Combined with `fr` (duplicate top before `dx`), you can pull any of the three inputs at any point in the output construction without losing the pointer.

### The gauntlet task

The gauntlet grades the submitted program against 3 fixed test-case triples (`tester/creator/you`). Each run provides three lines of stdin; the program must print:

```
Hello I am {in3}, and I like {in2}.
I hate {in1}.
```

The hard part is that `in1` is read **first** but printed **last** — a straightforward three-`fi` then linear output won't work without the `dx` backward-walk.

## Exploitation

### Encoder (`ac.py`)

Characters are encoded token-by-token. To encode a character with ASCII value $c$:

$$\text{val} = c - 32, \quad \text{tokens} = \text{greedy partition of val into at most 4 digits} \in [0,25]$$

```python
def encode_char(ch):
    val = ord(ch) - 32
    digs = []
    n = val
    while n > 0:
        d = min(25, n); digs.append(d); n -= d
    while len(digs) < 4:
        digs.append(0)
    return ''.join(chr(ord('a') + d) for d in digs)
```

### Program builder (`solve.py`)

The generated `.ac` program follows this structure:

1. Read all 3 inputs: `fi fi fi` (stack top = `in3`)
2. **Line 1:** push literal `"Hello I am "` → push `in3` (1× dx) → push literal `", and I like "` → push `in2` (2× dx) → push literal `"."` → `fo` (prints and clears)
3. **Line 2:** push literal `"I hate "` → push `in1` (3× dx) → push literal `"."` → `fo`

Helper macros:
- `DI(s)` — emits `zm a / <encoded s> / zz di / a` to push the literal string `s`
- `APP_INPUT(k)` — emits `zz fr` then `k` × `zz dx` to push the `k`-back input

The complete `solve.py` submits this via option [2] (gauntlet), collects the response (which includes the flag when all 3 runs pass), and prints it.

### Final solve

```python
import ac as A, re, time
from pwn import remote, context
context.log_level = 'warning'

def DI(s): return ["zm a", A.enc(s), "zz di", "a"]
def APP_INPUT(k): return ["zz fr"] + ["zz dx"] * k
def APP_LIT(s): return ["zz fr"] + DI(s)

def build():
    prog = ["zz fi", "zz fi", "zz fi"]
    prog += DI("Hello I am ");   prog += APP_INPUT(1)
    prog += APP_LIT(", and I like "); prog += APP_INPUT(2)
    prog += APP_LIT(".");         prog += ["zz fo"]
    prog += DI("I hate ");        prog += APP_INPUT(3)
    prog += APP_LIT(".");         prog += ["zz fo"]
    return prog

def gauntlet():
    prog = build()
    r = remote('po812e1n90q6.boroctf.com', 58298, timeout=25)
    r.recvuntil(b'gauntlet\n'); r.sendline(b'2'); r.recvuntil(b'finish!)\n')
    r.send(('\n'.join(prog + ['ex'])).encode() + b'\n\n\n')
    time.sleep(3)
    out = b''
    while True:
        try:
            c = r.recv(timeout=4)
            if not c: break
            out += c
        except: break
    r.close()
    return out.decode(errors='replace')

if __name__ == '__main__':
    print(gauntlet())
```

All 3 gauntlet runs return "pass!"; the server responds with the flag.

## Flag & lesson

`boroCTF{r3verse_by_guessncheck}`

**Why it worked:** The language was fully characterised by a small, systematic oracle-probing campaign (brute-force valid opcodes, then test each one in isolation). The `dx` backward-walk was the crux: once discovered, the input-reordering problem became trivial. The general lesson is **treat an unknown esolang like a black-box API**: enumerate the instruction set, characterise each instruction's stack effect in isolation, then compose them. The character-encoding scheme (weighted token sum) is also worth internalising — it recurs in obfuscated-string challenges where printable ASCII is hidden behind arithmetic bases.
