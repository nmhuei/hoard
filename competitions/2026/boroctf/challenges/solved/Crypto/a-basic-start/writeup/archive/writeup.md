# A basic start · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{B@5ics_0f_B@si6s}`

## Challenge

> We, the Boro Cyber Division have been spying on the chats of a group of local hackers.
> We used to be able to decrypt their chats from base64 but they seemed to have changed their encoding.
> Can you find out what they're talking about now?

Offline challenge. One file: `chal.txt` (442 B).

## Recon

`chal.txt` has two sections:

**Before new encoding** — a standard base64 blob. Decoding it gives a plaintext chat:

```
User1: Hey, I think the Boro team is onto us!
User2: No Way! They're going to send the CTF participants after us!
User3: It'll be okay, we'll move to another base encoding!
```

This "before" block is a red herring / tutorial label — it exists solely to show that the hackers *used* to use base64 and are now moving to something else.

**After New encoding** — a second blob using a printable ASCII charset that includes symbols like `{}[]!#$%&()`:

```
j2_1+iZB_6AveF[p/Uxg,WT[#F]4pE&m:%gZ6=0{8!Z%F.0Dj2_1rjZB!8O;R@RnqM...
```

## Vulnerability / key insight

The challenge name and description both hint at "a basic (base) encoding". The base64 block decodes to hackers saying they will "move to another base encoding" — so the second blob is encoded in *some* base-$N$ scheme.

Ruling out candidates:

- **Base85 / Ascii85** — Ascii85's alphabet is `0–9 A–Z a–z ! # $ % & ( ) * + - ; < = > ? @ ^ _ { | } ~` (85 chars) but does not include `[` or `]`, which appear in the ciphertext. This rules out standard Ascii85.
- **Base91 (basE91)** — uses 91 printable ASCII characters: `A–Z a–z 0–9 ! # $ % & ( ) * + , . / : ; < = > ? @ [ ] ^ _ \` { | } ~` and `"`. The ciphertext's full charset — including `[`, `]`, `|`, `{`, `}`, `!`, `#`, `%`, `^` — is a valid subset of the basE91 alphabet.

The hint "another base encoding" + the unusual symbol-rich alphabet points directly to **basE91**, a lesser-known scheme that encodes binary data using 91 printable ASCII characters.

**basE91 mechanics:** Two input characters are combined as $v = c_1 + c_2 \times 91$. Depending on whether $v \bmod 8192 > 88$, either 13 or 14 bits are extracted per pair; this adaptive bit-width gives basE91 a better compression ratio than base64 (~23% overhead vs ~33%).

## Exploitation

Implement basE91 decode directly (no third-party library needed) and apply it to the second blob.

```python
#!/usr/bin/env python3
"""A basic start (BoroCTF Crypto) — the 'new base encoding' is base91."""

CIPHER = ('j2_1+iZB_6AveF[p/Uxg,WT[#F]4pE&m:%gZ6=0{8!Z%F.0Dj2_1rjZB!8O;R@RnqM'
          '_1:WGk$yV%J_;mz2gZY^rN$F90axFl]UgZk>;N%y60;mYiSP8=SH)S<Ry*yCrbVu'
          '_15Wy{L%;EU,fr&A2N|ir}XxI(pBZ%w<d9P')

ALPHABET = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "abcdefghijklmnopqrstuvwxyz"
            "0123456789!#$%&()*+,./:;<=>?@[]^_`{|}~\"")
DEC = {c: i for i, c in enumerate(ALPHABET)}


def b91decode(s):
    v = -1; b = 0; n = 0; out = bytearray()
    for ch in s:
        if ch not in DEC:
            continue
        c = DEC[ch]
        if v < 0:
            v = c
        else:
            v += c * 91
            b |= v << n
            n += 13 if (v & 8191) > 88 else 14
            while n > 7:
                out.append(b & 255); b >>= 8; n -= 8
            v = -1
    if v >= 0:
        out.append((b | v << n) & 255)
    return bytes(out)


if __name__ == "__main__":
    pt = b91decode(CIPHER).decode()
    print(pt)
    import re
    m = re.search(r"boroCTF\{[^}]*\}", pt)
    print("FLAG:", m.group(0))
```

Running `python3 solve.py` produces the decoded chat, ending with the flag.

## Flag & lesson

```
boroCTF{B@5ics_0f_B@si6s}
```

**Lesson:** When a challenge says "moved to another base encoding" and the ciphertext uses an unusual symbol-rich charset, enumerate lesser-known base-$N$ schemes (base91, base85, base58, base32, base45 …) by matching the observed alphabet against each scheme's defined charset. basE91 is a reliable fingerprint: look for `[`, `]`, and `"` in the blob alongside the usual printable symbols — those characters are in basE91 but absent from Ascii85 and most other common encodings.
