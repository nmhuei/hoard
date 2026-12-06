# Et Tu, Brute · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{@fr13ndn0mor3}`

## Challenge

> Stabbed by his own men. Each stab wound marked how betrayed he was. Can you reverse the damage?
>
> `erurFWI{@iu13qgq0pru3}`

Offline / description-only — no handout file, no remote service.

## Recon

The challenge title is a direct reference to the line "Et tu, Brute?" — Julius Caesar's dying words to his friend Brutus. The flavour text "each stab wound marked how betrayed he was" is the shift hint.

The ciphertext sits in the challenge description:

```
erurFWI{@iu13qgq0pru3}
```

Known plaintext: the flag format is `boroCTF{…}`. Comparing the first 7 alpha-only characters:

| Position | CT  | PT  | Ord diff (mod 26) |
|----------|-----|-----|-------------------|
| 0        | `e` | `b` | 3                 |
| 1        | `r` | `o` | 3                 |
| 2        | `u` | `r` | 3                 |
| 3        | `r` | `o` | 3                 |
| 4        | `F` | `C` | 3                 |
| 5        | `W` | `T` | 3                 |
| 6        | `I` | `F` | 3                 |

Constant shift of $+3$ across all letters — classic Caesar cipher with shift 3. Digits and symbols (`@`, `{`, `}`, numbers) are unchanged.

## Vulnerability / Key Insight

This is a **Caesar cipher** — the most famous classical substitution cipher, attributed to Julius Caesar himself. Each letter in the plaintext is shifted forward by a fixed number of positions in the alphabet; decryption shifts backward by the same amount.

**The clue was in the title and flavour text.** "Brute" → Brutus → the conspirator who stabbed Caesar. Ancient sources record varying numbers, but the conventional CTF/cultural shorthand here is the shift amount itself: the per-character difference between known ciphertext and the known prefix `boroCTF{` is exactly $3$. The puzzle encodes "betrayal = 3 wounds = shift 3".

General technique: whenever you see a scrambled flag and the format is known (`boroCTF{`, `grey{`, `CTF{`, etc.), use **known-plaintext analysis** — align the prefix against the ciphertext, compute the per-character difference modulo 26 (for letters), confirm it is constant, and you have your shift.

Key properties of Caesar:
- Only 26 possible shifts — brute force is trivial even without known plaintext.
- Digits, spaces, punctuation, and other non-alpha characters pass through unchanged in the standard variant (as here).
- Case is preserved: uppercase letters shift within `A–Z`, lowercase within `a–z`.

## Exploitation

### Step 1 — Confirm the shift

```
CT prefix:  e r u r F W I
PT prefix:  b o r o C T F
Diff:       3 3 3 3 3 3 3  ✓ (mod 26, case-insensitive after adjustment)
```

Shift = 3. Decrypt = shift each alpha character back by 3 (i.e., subtract 3 mod 26).

### Step 2 — Decrypt

```python
ct = "erurFWI{@iu13qgq0pru3}"

def dec(s, sh):
    out = []
    for c in s:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            out.append(chr((ord(c) - base - sh) % 26 + base))
        else:
            out.append(c)  # digits and symbols pass through unchanged
    return ''.join(out)

flag = dec(ct, 3)
print(flag)
# boroCTF{@fr13ndn0mor3}
```

Running this yields `boroCTF{@fr13ndn0mor3}`.

The inner text `@fr13ndn0mor3` is leetspeak for "a friend no more" — fitting for Brutus.

### Step 3 — Self-verify

The solve script includes an `assert` to confirm the output matches expectations before treating it as the flag:

```python
assert flag == "boroCTF{@fr13ndn0mor3}"
```

Full solve script: `solve/attempt-claude-01/solve.py`.

## Flag & Lesson

```
boroCTF{@fr13ndn0mor3}
```

**Why it worked:** The Caesar cipher is trivially invertible once you know the shift, and the shift was either deducible from cultural context (Brutus, 3) or recoverable by known-plaintext analysis against the flag prefix. Digits and symbols are not shifted in this variant, so leetspeak characters (`1`, `3`, `0`) pass through to produce the readable plaintext.

**Lesson:** for any classical cipher, always try known-plaintext analysis first — a known flag format gives you several characters of crib immediately. For Caesar specifically, compute `(CT_char - PT_char) mod 26` for several alpha characters; if the result is constant, you have the key.
