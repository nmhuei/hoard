# 64 is life · Misc · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{s1xty_f0ur_b3auty}`

## Challenge

> Truth, broken into sixty-four.

Offline challenge — no remote service. Handout: `64.zip` (10.2 KB).

## Recon

Unzipping `64.zip` yields a directory `ctf_chunks/` containing exactly 64 small files. Each filename is a short string of Base64 characters (e.g. `Mg==`, `MjA=`, `MTI=`). Each file is 3 bytes of ASCII content.

Observations:
- Decoding a filename with `base64.b64decode` gives a decimal integer in the range 1–64. So the filenames encode the **chunk index**.
- Each file's content has the pattern `<one base64 char> + "40"`, e.g. `Y40`, `m40`, `9m40` (some are just `40` for the trailing/padding chunks).
- The "40" suffix is literal padding, not data — it is used to fill every file to a fixed size regardless of whether a payload character exists.

## Vulnerability / key insight

The puzzle is a **multi-layer Base64 encoding with filename-as-index**. The flag was encoded as a Base64 string, split character by character across 64 tiny files, and the ordering information was hidden in the filename (itself Base64-encoded). Two techniques are needed in sequence:

1. **Decode the filename** to recover the chunk's sort order.
2. **Extract one character per chunk** (the first character of the file content, ignoring the `40` padding).
3. **Concatenate** the extracted characters in index order to reconstruct the Base64-encoded flag.
4. **Decode the reconstructed Base64** to get the plaintext flag.

The general lesson: when a challenge hands you a collection of small artefacts with seemingly opaque filenames, immediately check whether the filenames encode ordering metadata. Here `base64(str(i))` was the scheme; in other challenges it might be hex, zero-padded decimal, or a hash of the index. Once you have the ordering, check whether content is itself encoded (here a second Base64 layer).

## Exploitation

### Step 1 — extract the zip

```bash
unzip 64.zip -d extracted/
# yields extracted/ctf_chunks/ with 64 files
```

### Step 2 — decode filenames to get sort order

```python
import base64, os
d = "extracted/ctf_chunks"
items = []
for fn in os.listdir(d):
    idx = int(base64.b64decode(fn).decode())   # filename = base64 of integer index
    content = open(os.path.join(d, fn), 'rb').read().decode()
    items.append((idx, content))
items.sort()
```

After sorting, `items` is a list of `(1, "Y40"), (2, "m40"), ...` in correct order.

### Step 3 — strip padding and reassemble Base64

The content `"Y40"` contributes the character `Y`; chunks that are purely `"40"` (indices 37–64) contribute nothing — they are trailing pad files beyond the message length.

```python
b64 = ''.join(c[0] for i, c in items if c[0] != '4')
```

This gives:

```
Ym9yb0NURntzMXh0eV9mMHVyX2IzYXV0eX0=
```

### Step 4 — final Base64 decode

```python
import base64
print(base64.b64decode(b64).decode())
# -> boroCTF{s1xty_f0ur_b3auty}
```

### Full solve script

```python
import base64, os

d = "extracted/ctf_chunks"
items = []
for fn in os.listdir(d):
    idx = int(base64.b64decode(fn).decode())   # filename = base64 of chunk index
    content = open(os.path.join(d, fn), 'rb').read().decode()
    items.append((idx, content))
items.sort()

# each chunk = <b64char> + "40" pad; trailing chunks beyond the message are just "40"
b64 = ''.join(c[0] for i, c in items if c[0] != '4')
print(base64.b64decode(b64).decode())
```

## Flag & lesson

```
boroCTF{s1xty_f0ur_b3auty}
```

The whole challenge is two layers of Base64 — one on the filenames (hiding the ordering) and one on the payload (hiding the flag). The "64" in the title is a triple pun: 64 files, Base**64** encoding, and the phrase "64 is life". When you see a collection of seemingly random short filenames, decode them as the first step — they almost always carry metadata (index, hash, or timestamp) that unlocks the intended reconstruction order.
