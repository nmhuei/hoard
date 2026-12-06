# Anatomically Incorrect · Crypto · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{IFOoNEdHtEFlAgS}`

## Challenge

> Hey, I found this random assortment of characters on the ground in class.
> What does it mean?
>
> ```
> 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4 1s2 2s2 2p6 3s2 3p6 1s2 2s2 2p6 3s2 3p6
> 4s2 3d3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d2 1s2 2s2 2p6 3s2 3p6 4s2
> 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f13 1s2 2s2 2p6 3s2 3p4 1s2
> 2s2 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2
> 5f14 6d9 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6
> 7s2 5f14 6d10 7p3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6
> ```
>
> This challenge does not contain boroCTF in the solution. Please put in the
> format boroCTF{ExAmPlE}.

Handout: `table.png` — a 2048×2056 px image of a **fictional circular periodic table**.

Remote: None (offline).

## Recon

The ciphertext is a sequence of electron configurations separated by gaps.
Observing that each configuration begins with `1s2` gives the grouping rule:
each new `1s2` starts a fresh element's ground-state configuration.

The handout image (`table.png`) is a non-standard **concentric-ring** periodic table.
Instead of the conventional rectangular layout, elements are arranged in a spiral:
- Period 1 (H=1, He=2) sits at the centre.
- Each subsequent period occupies one concentric ring, starting at the **top** (12 o'clock, $90°$) and running **counter-clockwise**.
- Ring element counts: 8, 8, 18, 18, 32, 32 (periods 2–7), matching real chemistry.
- The symbols in each cell are **made-up two-letter codes** — this is the "anatomically incorrect" part (it is not the real periodic table).

Anchor labels confirmed visually in the image: element 3 labelled "T" at the top of ring 1; element 9 labelled "Pr" at the right (0°), confirming counter-clockwise ordering.

## Vulnerability / key insight

This is a **two-stage substitution cipher** built on chemistry knowledge:

**Stage 1 — electron configurations → atomic numbers.**
Each space-delimited electron-configuration token (e.g. `4p4`) encodes a subshell population. The superscript integer is the **electron count** for that subshell. Summing all electrons in a full ground-state configuration gives the element's **atomic number** $Z$. For example:

$$1s^2\;2s^2\;2p^6\;3s^2\;3p^6\;4s^2\;3d^{10}\;4p^4 \;\longrightarrow\; 2+2+6+2+6+2+10+4 = 34$$

This yields the sequence: $Z \in \{34, 18, 23, 40, 101, 16, 4, 111, 115, 54\}$.

**Stage 2 — atomic numbers → fictional symbols.**
Each $Z$ maps to a cell in the circular table according to its period and position within that ring. The made-up 2-letter symbol at that cell is read out. Real element symbols (Se, Ar, V, Zr, Md, S, Be, Rg, Mc, Xe) are a red herring — only the fictional table's symbols matter.

General lesson: when a crypto challenge gives you what looks like domain-specific gibberish, identify the encoding layer first (here: chemistry notation → numbers) before trying to decode the second layer (number → table lookup). The domain knowledge is never the hard part — it is always the signal-extraction step.

## Exploitation

### Step 1 — Parse the ciphertext into groups and sum electrons

Each contiguous run of subshell tokens — delimited by the reappearance of `1s` at the start of a new run — is one element's configuration. Parse, then sum the trailing integer from each token:

```python
data = """1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4 1s2 2s2 2p6 3s2 3p6 ..."""
toks = data.split()
groups = []
cur = []
for t in toks:
    if t.startswith("1s") and cur:
        groups.append(cur); cur = [t]
    else:
        cur.append(t)
if cur:
    groups.append(cur)

def el(tok):
    i = len(tok)
    while tok[i-1].isdigit(): i -= 1
    return int(tok[i:])

atomic = [sum(el(x) for x in g) for g in groups]
# -> [34, 18, 23, 40, 101, 16, 4, 111, 115, 54]
```

### Step 2 — Map each atomic number to a fictional symbol

The circular table's geometry (2048×2056 image, centre ~(1024, 1028), ring radii approximately 190/285/430/620/770/910 px) was used to crop each cell and read the label. The mapping, established by visual inspection of `table.png`:

| $Z$ | Fictional symbol |
|-----|-----------------|
| 34  | I               |
| 18  | F               |
| 23  | Oo              |
| 40  | N               |
| 101 | Ed              |
| 16  | Ht              |
| 4   | E               |
| 111 | Fl              |
| 115 | Ag              |
| 54  | S               |

```python
fake = {
    34: "I", 18: "F", 23: "Oo", 40: "N", 101: "Ed",
    16: "Ht", 4: "E", 111: "Fl", 115: "Ag", 54: "S"
}
msg = "".join(fake[a] for a in atomic)   # IFOoNEdHtEFlAgS
print("FLAG: boroCTF{%s}" % msg)
```

Concatenated in order: `I F Oo N Ed Ht E Fl Ag S` = **IFOoNEdHtEFlAgS**, which reads phonetically as "I FOUND THE FLAGS".

The casing matches the fictional table symbols (Capital + lowercase), and the format note in the README (`boroCTF{ExAmPlE}`) confirms to preserve that mixed casing.

### Full solve script (`solve/attempt-claude-01/solve.py`)

```python
#!/usr/bin/env python3
"""Anatomically Incorrect (BoroCTF Crypto 200).

Step 1: ciphertext = real electron configurations. Sum electrons per
        space-grouped config -> atomic number.
Step 2: atomic numbers index the FICTIONAL circular periodic table in
        handout/table.png (concentric spiral: each period = one ring,
        starts at TOP=90deg, runs COUNTER-CLOCKWISE; P1 center H1/He2;
        ring radii ~ 190/285/430/620/770/910 px; cell counts 8/8/18/18/32/32).
        Anchors verified in image: T3@top of ring1, Pr9@right of ring1.
        Each cell's made-up 2-letter symbol, read in order, = the message.
"""
data = """1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p4 1s2 2s2 2p6 3s2 3p6 1s2 2s2 2p6 3s2 3p6
4s2 3d3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d2 1s2 2s2 2p6 3s2 3p6 4s2
3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2 5f13 1s2 2s2 2p6 3s2 3p4 1s2
2s2 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6 7s2
5f14 6d9 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f14 5d10 6p6
7s2 5f14 6d10 7p3 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6"""
toks = data.split(); groups = []; cur = []
for t in toks:
    if t.startswith("1s") and cur: groups.append(cur); cur = [t]
    else: cur.append(t)
if cur: groups.append(cur)
def el(tok):
    i = len(tok)
    while tok[i-1].isdigit(): i -= 1
    return int(tok[i:])
atomic = [sum(el(x) for x in g) for g in groups]   # [34,18,23,40,101,16,4,111,115,54]
fake = {34:"I",18:"F",23:"Oo",40:"N",101:"Ed",16:"Ht",4:"E",111:"Fl",115:"Ag",54:"S"}
msg = "".join(fake[a] for a in atomic)             # IFOoNEdHtEFlAgS ~ "I FOUND THE FLAGS"
print("Atomic:", atomic)
print("Symbols:", " ".join(fake[a] for a in atomic))
print("FLAG: boroCTF{%s}" % msg)
```

## Flag & lesson

```
boroCTF{IFOoNEdHtEFlAgS}
```

**Why it worked:** the challenge is a two-layer substitution: electron-configuration text → atomic number (via summing electron counts) → fictional table symbol (via visual lookup). The "anatomically incorrect" title flags that the table is non-standard — the real-element symbols are a deliberate red herring. Recognising that each chemistry notation block encodes exactly one integer collapses the entire puzzle: once you have the integers, it is just a lookup table.

**General lesson:** when a cipher uses domain-specific notation, first ask "what number does this encode?" (orbital notation → $Z$), then ask "what lookup table does that number index?" Decoupling the two stages makes each trivial independently.
