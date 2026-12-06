# Billie Eilish · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{im_a_good_guy}`

## Challenge

> Although she is so beautiful, its whats on the inside that matters.

Offline challenge. Single handout: `billie.jpg` (244.1 KB).

## Recon

Running `file billie.jpg` confirms a standard JPEG image (1500×1000). Initial visual inspection shows a photo of Billie Eilish — nothing obviously suspicious.

Key triage steps:

1. **`strings billie.jpg`** — no flag in plaintext strings.
2. **`binwalk billie.jpg`** — reveals a `PK` ZIP signature embedded at offset 134843, *after* the JPEG EOI (`0xFFD9`) marker.
3. **`exiftool billie.jpg`** / EXIF metadata — nothing useful.
4. **`steghide`** / **`zsteg`** — no hidden data in the image pixels themselves.

The interesting finding is the appended ZIP: data after the JPEG end-of-image is invisible to photo viewers but fully accessible to a ZIP parser, since PKZIP ignores leading non-ZIP bytes.

## Vulnerability / key insight

**Polyglot file / appended archive steganography.** A JPEG file ends at its `0xFFD9` EOI marker; any bytes after that are silently ignored by image viewers. An attacker (or challenge author) can concatenate a valid ZIP archive directly after the EOI, creating a file that opens as an image *and* as a ZIP. This is a classic CTF technique — `binwalk` detects it by scanning for the `PK\x03\x04` local-file-header magic anywhere in the binary, not just at offset 0.

The inner ZIP uses **ZipCrypto** (the legacy ZIP password scheme, identifiable via the general-purpose bit flag `0x0009` in the local header). ZipCrypto is weak against dictionary attacks because it reveals enough ciphertext structure for plaintext verification without decrypting the full content — exactly what `fcrackzip -u` exploits.

**General lesson:** when a challenge says "what's on the inside," always run `binwalk` on every binary blob. Appended ZIPs (and other formats — 7z, tar, PE, ELF inside JPEG/PNG) are one of the first things to look for. Then check whether the inner archive is password-protected, and if so, whether the password is dictionary-crackable.

## Exploitation

### Step 1 — extract the appended ZIP

The `PK\x03\x04` magic starts at byte offset 134843. Carve it out:

```python
d = open("handout/billie.jpg", "rb").read()
i = d.find(b"PK\x03\x04")
open("extracted.zip", "wb").write(d[i:])
```

Or equivalently with `binwalk -e billie.jpg`.

### Step 2 — crack the ZIP password

`unzip -l extracted.zip` shows one entry: `eilish.png`, ZipCrypto-encrypted.

```bash
fcrackzip -u -D -p rockyou.txt extracted.zip
```

Password found: **`badguy`** (thematically paired with the flag's `im_a_good_guy`).

### Step 3 — extract the inner file

```bash
unzip -P badguy extracted.zip
# produces: out/eilish.png  (actually a JPEG, despite the .png extension)
```

The file is a 1024×1024 JPEG with Google Gemini C2PA/SynthID metadata — an AI-generated image of Billie Eilish wearing a t-shirt.

### Step 4 — read the flag

No flag appears in `strings`, EXIF, thumbnail, `steghide`, `zsteg`, or `binwalk` of the inner image. The challenge description — "its whats on the inside that matters" — refers to the *visual* content. Rendering the image and upscaling the t-shirt area reveals the flag printed on the shirt:

```
boroCTF{im_a_good_guy}
```

### Reproduction one-liner

```bash
python3 -c 'd=open("handout/billie.jpg","rb").read();i=d.find(b"PK\x03\x04");open("extracted.zip","wb").write(d[i:])'
fcrackzip -u -D -p rockyou.txt extracted.zip   # pw: badguy
unzip -P badguy extracted.zip                  # eilish.png — flag on t-shirt
```

## Flag & lesson

```
boroCTF{im_a_good_guy}
```

Two layers to this challenge:

1. **File format awareness:** JPEG files end at `0xFFD9`; bytes appended after are invisible to viewers. `binwalk` finds embedded archives regardless of position.
2. **The "inside" is visual:** once the inner image is extracted, the flag is literally printed on a t-shirt in the rendered picture — not hidden in metadata or steganography. When all automated tools come up empty, look at the image with your eyes.

The password `badguy` paired with the flag `im_a_good_guy` is a deliberate thematic hint (Billie Eilish's song "bad guy").
