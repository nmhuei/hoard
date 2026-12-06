# File File Crocodile · Misc · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{n3v3r_sm1l3_4t_4_p0lygl0t_cr0c0d1l3}`

## Challenge

> We managed to snap a picture of the infamous File File Crocodile, but right before the flash went off, he swallowed a locked archive containing our flag! He's a master of disguise and his stomach acid has slightly digested the file signatures. Interrogating him didn't work as the only word he seemed to know was "croc".
>
> Can you cut him open, perform some surgery, and get our archive back?

Offline challenge. One file: `file_file_crocodile.png` (882.6 KB).

## Recon

`file file_file_crocodile.png` reports a valid PNG, 800×1280 pixels. Checking the raw bytes reveals that the PNG terminates correctly with an `IEND` chunk at offset ~903581, but there are **239 bytes of trailing data** appended after the `IEND` marker.

Those 239 bytes are clearly a ZIP archive — the internal structure (local file headers, central directory, end-of-central-directory record) is recognisable by offsets and lengths — but every PK magic byte pair has been replaced with `FC`:

| Original ZIP magic | Replaced with | Meaning                           |
|--------------------|---------------|-----------------------------------|
| `PK\x03\x04`      | `FC\x03\x04`  | Local file header                 |
| `PK\x01\x02`      | `FC\x01\x02`  | Central directory header          |
| `PK\x05\x06`      | `FC\x05\x06`  | End of central directory record   |

`PK\x07\x08` (data descriptor) was left intact.

The challenge text hints at both facts: "stomach acid has slightly digested the file signatures" = PK bytes swapped to FC, and "the only word he seemed to know was croc" = the ZIP password.

## Vulnerability / key insight

This is a **polyglot file + signature-patching** forensics challenge. The two general techniques it teaches:

1. **PNG polyglots / appended data:** Most image parsers stop at `IEND` and ignore trailing bytes. Appending a second file format after `IEND` creates a polyglot that looks like a valid PNG to image viewers but carries hidden data. Always check whether bytes remain after the nominal EOF marker of the outer format.

2. **Magic-byte restoration:** File-type detection (by `file`, by tools like `binwalk`, by hex editors) relies on the "magic number" at known offsets. Replacing those bytes with a custom marker (`FC` here for "File File Crocodile") breaks automated detection but is trivially reversible: scan for the marker and substitute the real bytes back. The rest of the ZIP structure (offsets, sizes, checksums) stays intact because only the two-byte `PK` prefix was touched.

The password hint ("croc") is delivered in-flavour via the challenge narrative — a reminder that steganography/forensics puzzles often encode the decryption key in the challenge description itself.

## Exploitation

### Step 1 — Find the trailer

```python
data = open('handout/file_file_crocodile.png', 'rb').read()
i = data.find(b'IEND')
trail = data[i + 8:]   # skip 'IEND' (4 bytes) + CRC (4 bytes)
print(len(trail))      # 239
```

### Step 2 — Restore the PK magic bytes

```python
zip_bytes = (trail
    .replace(b'FC\x03\x04', b'PK\x03\x04')   # local file header
    .replace(b'FC\x01\x02', b'PK\x01\x02')   # central directory header
    .replace(b'FC\x05\x06', b'PK\x05\x06'))  # end of central directory
open('recovered.zip', 'wb').write(zip_bytes)
```

### Step 3 — Extract with the password

```bash
unzip -P croc recovered.zip
# inflating: flag.txt
# boroCTF{n3v3r_sm1l3_4t_4_p0lygl0t_cr0c0d1l3}
```

### Final solve script

```python
#!/usr/bin/env python3
# File File Crocodile - PNG polyglot hiding a ZIP whose PK signatures were
# replaced with "FC" (the crocodile's mark). Fix sigs, then password = "croc".
data = open('handout/file_file_crocodile.png', 'rb').read()
i = data.find(b'IEND')
trail = data[i + 8:]                       # 239 bytes appended after IEND
zip_bytes = (trail
    .replace(b'FC\x03\x04', b'PK\x03\x04')   # local file header
    .replace(b'FC\x01\x02', b'PK\x01\x02')   # central directory header
    .replace(b'FC\x05\x06', b'PK\x05\x06'))  # end of central directory
open('recovered.zip', 'wb').write(zip_bytes)
# unzip -P croc recovered.zip  ->  flag.txt
print("recovered.zip written; password = croc")
```

Then: `unzip -P croc recovered.zip` extracts `flag.txt` containing the flag.

## Flag & lesson

```
boroCTF{n3v3r_sm1l3_4t_4_p0lygl0t_cr0c0d1l3}
```

Two lessons worth internalising:

- **Always check for data after the EOF marker** of any container format (`IEND` for PNG, `TRAILER!!!` for TAR, `%%EOF` for PDF). `binwalk` or a quick `find + tell offset` script catches these immediately.
- **Custom magic-byte stomping is a one-liner to reverse** — the challenge author has to preserve the rest of the structure for the ZIP to be valid, so only the two bytes they advertise as "digested" ever need fixing. Read the flavour text; it usually names exactly what was changed.
