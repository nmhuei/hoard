# kitty kitty meow meow · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{f0r3nsic_@nalysis#}`

## Challenge

> aww... so cute!

Offline challenge. Single handout file: `meow.jpg` (168.8 KB).

No remote service; no connection info.

## Recon

`file meow.jpg` confirms a legitimate JPEG: `JPEG image data, Exif standard, 960x720, components 3`. The Exif description reads `OLYMPUS DIGITAL CAMERA` — a normal camera-origin photo of (presumably) a cat.

Initial triage:

- `strings meow.jpg | grep boroCTF` → **immediate hit**: `boroCTF{f0r3nsic_@nalysis#}` visible in plaintext near the end of the file.
- Hex inspection confirms the flag is appended *after* the JPEG end-of-image marker `\xFF\xD9`:

```
offset 0x2a2fb  →  FF D9          (JPEG EOI marker — image ends here)
offset 0x2a2fd  →  boroCTF{f0r3nsic_@nalysis#}\n   (28 bytes of plaintext)
```

The JPEG image itself is intact and valid; the flag is simply tacked on after the image data.

## Vulnerability / key insight

**Data appended after a container's terminator is invisible to viewers but trivially readable by byte-level tools.**

Most image viewers (and even many forensics tools) stop reading at the JPEG end-of-image marker (`\xFF\xD9`). A file can therefore carry arbitrary hidden data in its "dead zone" — bytes that follow the terminator. This is one of the oldest and simplest steganography/hiding techniques:

- A JPEG viewer shows only the cat photo.
- `strings`, `hexdump`, `binwalk`, or a Python `open(...,'rb').read()` reveals everything past the terminator.

The general lesson: **always check past the nominal end-of-container marker**. For JPEG: past `\xFF\xD9`. For PNG: past `IEND`. For ZIP: extra data before/after the central directory. `binwalk` automates this check across many formats.

## Exploitation

No scripting needed — this is a T0 triage step. Two equivalent one-liners:

```bash
# Option A — strings grep
strings meow.jpg | grep 'boroCTF'

# Option B — python byte inspection
python3 -c "
data = open('meow.jpg','rb').read()
eoi = data.rfind(b'\xff\xd9')
print('JPEG ends at offset', hex(eoi))
print('Trailing bytes:', data[eoi+2:])
"
```

Output of Option B:

```
JPEG ends at offset 0x2a2fb
Trailing bytes: b'boroCTF{f0r3nsic_@nalysis#}\n'
```

The flag is the trailing plaintext — no decoding, no steganography password, no LSB extraction required.

## Flag & lesson

```
boroCTF{f0r3nsic_@nalysis#}
```

**Lesson:** the first three moves on any opaque binary file in a forensics challenge are `file`, `strings`, and `binwalk` (or a hex tail). Bytes appended after a format's terminator are the lowest-effort hiding place — and the first place to look. A JPEG viewer only processes up to `\xFF\xD9`; everything after it is invisible to the viewer but fully legible at the byte level.
