# Babel's Vault · Crypto · 300 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{oneSeedCipherInInfinity}`

## Challenge

> My friend sent me a random codebase with a Library of Babel implementation. Apparently the author is well known to hide secrets in his code, but I don't see any here.

Offline challenge (no remote service). Two files provided:

- `AUTHORSNOTE.txt` — a 940-character text note written by the "author".
- `babel.py` — a Python script that implements two Library of Babel functions: `page_from_seed` (generates a 940-char text page from an integer seed) and `image_from_seed` (generates a 15×15 pixel image from an integer seed).

## Recon

**`babel.py` — what the two functions do:**

```
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz., "  # 55 chars

C = 354428011147373...210740   # a fixed ~900-digit constant

page_from_seed(seed):
    seed += C
    for 940 iterations: seed, rem = divmod(seed, 55); emit ALPHABET[rem]

image_from_seed(seed):
    seed -= (C - 1)
    for 225 iterations: seed,r = divmod(seed,256); seed,g = divmod(seed,256);
                         seed,b = divmod(seed,256); emit (r,g,b)
```

Both functions decode a large integer into a sequence of values using repeated `divmod` — this is just **mixed-radix base conversion**. `page_from_seed` converts `seed + C` from base 55, yielding 940 characters. `image_from_seed` converts `seed - (C-1)` from base 256 triples, yielding 225 RGB pixels.

**`AUTHORSNOTE.txt`** is exactly 940 characters long, contains only characters from the 55-char `ALPHABET`, and reads as a plausible author's note describing an obsession with ciphers and the Library of Babel — but that's cover. The key observation: it is a *valid page* in this library, i.e. there exists some seed $s$ such that `page_from_seed(s) == AUTHORSNOTE`.

## Vulnerability / Key Insight

The Library of Babel is a bijection: every page is uniquely identified by a seed, and every seed uniquely identifies a page. This means:

**Any string of ALPHABET characters of length 940 encodes a unique integer** (the base-55 number whose digits are the character indices, reading right-to-left the way divmod peels off least-significant "digits" first). And the corresponding seed is that integer minus $C$.

The author's trick is that they *chose* `AUTHORSNOTE.txt` so that its base-55 integer value $\approx 2C$. This means the note's seed $s_{\text{note}} = \text{base55}(\text{note}) - C \approx C$.

Now feed $s_{\text{note}}$ to `image_from_seed`:

$$\text{image\_from\_seed}(s_{\text{note}}) \text{ decodes } s_{\text{note}} - (C - 1) = \text{base55}(\text{note}) - C - (C - 1) \approx 1$$

The result is a tiny positive integer. Decomposed as 225 RGB triples of bytes, almost all are $(0,0,0)$ — only the first handful of pixels carry nonzero values.

**Each nonzero pixel $(r, g, b)$ is read as the 3-digit decimal index $r \times 100 + g \times 10 + b$ into `AUTHORSNOTE.txt`.** Those indices, concatenated, spell out the flag.

This is the steganographic cipher the author hints at in the note: a one-seed cipher — the same seed that locates the note-as-a-page also, when fed to the dual image function, emits pointers back into the note that extract the secret.

## Exploitation

### Step 1 — Convert the note to base 55, recover its seed

```python
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz., "
C = 354428011147373...210740    # full constant from babel.py

note = open("handout/AUTHORSNOTE.txt").read().strip()
assert len(note) == 940 and all(c in ALPHABET for c in note)

val = sum(ALPHABET.index(ch) * (55 ** i) for i, ch in enumerate(note))
s_note = val - C
assert page_from_seed(s_note) == note   # sanity check — confirms note is a valid page
```

The loop computes $\sum_{i=0}^{939} \text{idx}(ch_i) \cdot 55^i$ — the inverse of the divmod strip performed by `page_from_seed`.

### Step 2 — Feed the same seed to the image function

```python
pix = image_from_seed(s_note)
# pix is a list of 225 (r,g,b) tuples; almost all are (0,0,0)
```

Because $s_{\text{note}} - (C-1) \approx 1$, the resulting integer is tiny, so the divmod unpacking yields mostly zero bytes with a few small nonzero values near the start.

### Step 3 — Read pixel values as note indices

```python
idxs = [r * 100 + g * 10 + b for (r, g, b) in pix if any((r, g, b))]
content = "".join(note[i] for i in idxs)
```

Each nonzero pixel encodes a decimal index (0–939) into the 940-character note. Looking up those indices yields the flag text: `boroCTFoneSeedCipherInInfinity`.

### Step 4 — Format the flag

```python
flag = "boroCTF{" + content[len("boroCTF"):] + "}"
# -> boroCTF{oneSeedCipherInInfinity}
```

### Full solve script

```python
#!/usr/bin/env python3
"""
Babel's Vault — BoroCTF (Crypto)

Mechanism:
  babel.py is a "Library of Babel" cipher.
    page_from_seed(s):  reads (s + C) in base 55  -> 940 chars over ALPHABET
    image_from_seed(s): reads (s - (C-1)) in base 256 -> 225 RGB pixels (15x15)
  C = 3544...210740 (page offset).  Image offset = C-1.

  AUTHORSNOTE.txt is itself a valid 940-char page. It is the page at seed
  s_note = base55(note) - C   (verified: page_from_seed(s_note) == note).

  The author CHOSE the note so that base55(note) ~= 2*C, hence feeding the SAME
  seed to the image (the "vault" with the +1/-1 offset) yields a tiny number that
  fills only the first 30 pixels with small RGB values (0-9).

  Each of those 30 nonzero pixels (r,g,b) is read as a 3-digit number r*100+g*10+b.
  Those numbers (all < 940) are INDICES into the AUTHORSNOTE; note[index] for each
  spells out the flag content.
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz., "

C = 3544280111473730708053245299989391042767576758035584864941532983135054385557471251704821961386898312952351964196705929826341249470519527773307760368822866900966805815753783068278548889349543836665523403111718186997472794240513576677869825688599823331092898287899996264278269354262097367564267677985828908400500707121377219995176583385300541638295354464311206278755010401435473144570173464172412737197483163126708640611111755946517658691304892609064813042342902954285745650501185977562418697449354739194065674403430633124423296499205604238088150946292640221318345446017156426656091977240638980387148703351277645718842961379999132951403363512627382489422678491488260403398014102112968841831936470901996301563503272667081474922124353314684967385101874673580717751673824894005780231341138701194842806792826036185271997590257184157891029079248272716184428615345223572737800771414583827486604012918447453378619139203425502567588311766937531579471783883776921510463902447459192002903668439339367698561804477554118223057356090123647104536282589308133717504102614630566883587793581106113480594140252677079605252667084920586048774567258627948087729764085140275916850838797734645018228017677186615682342298879202024669682833247709455595753390238081225529423581678612691506078696488969557625809042278231192266386181580425562138375768960369481077336572739704208027288671754433737184214354385513799418186944719726773638087678099468872606008140456207755545554080863739477466519505964638306396494029183622376705088300283305471170800631112469233319212179598413217953065812070331861550944186174772676827842831404140855872702484641500200252525965833210740
C_IMG = C - 1


def page_from_seed(seed):
    seed += C
    out = []
    for _ in range(940):
        seed, r = divmod(seed, 55)
        out.append(ALPHABET[r])
    return "".join(out)


def image_from_seed(seed):
    seed -= C_IMG
    pix = []
    for _ in range(225):
        seed, r = divmod(seed, 256)
        seed, g = divmod(seed, 256)
        seed, b = divmod(seed, 256)
        pix.append((r, g, b))
    return pix


def main():
    note = open("../../handout/AUTHORSNOTE.txt").read().strip()
    assert len(note) == 940 and all(c in ALPHABET for c in note)

    # AUTHORSNOTE is a page -> recover its seed.
    val = sum(ALPHABET.index(ch) * (55 ** i) for i, ch in enumerate(note))
    s_note = val - C
    assert page_from_seed(s_note) == note, "note is not page(s_note)"

    # Feed that seed to the image. Nonzero pixels' (r,g,b) -> 3-digit index into note.
    pix = image_from_seed(s_note)
    idxs = [r * 100 + g * 10 + b for (r, g, b) in pix if any((r, g, b))]
    content = "".join(note[i] for i in idxs)
    print("decoded content:", content)         # boroCTFoneSeedCipherInInfinity

    flag = "boroCTF{" + content[len("boroCTF"):] + "}"
    print("FLAG:", flag)
    return flag


if __name__ == "__main__":
    main()
```

## Flag & Lesson

```
boroCTF{oneSeedCipherInInfinity}
```

**Why it worked:** The Library of Babel is a bijection between integers and strings. The author engineered `AUTHORSNOTE.txt` so that its base-55 numeric value is approximately $2C$ — making its seed $s_{\text{note}} \approx C$. The dual image function subtracts $C-1$ from the seed, leaving a tiny integer whose base-256 decomposition encodes character indices back into the note. The "cipher" is a self-referential steganographic scheme: the note hides pointers to its own characters, spelled out via the pixel values of its own image-dual.

**General technique:** when two encoding functions share a common large offset constant and differ by just $\pm 1$, look for inputs crafted to sit at the boundary — the "cross-function" evaluation will yield a near-zero residual that encodes structured data. Mixed-radix base conversion is always reversible: if you can read the forward direction, you can recover any input by inverting the digit-strip loop.
