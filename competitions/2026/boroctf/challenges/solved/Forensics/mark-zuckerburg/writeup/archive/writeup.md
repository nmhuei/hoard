# Mark Zuckerburg · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{M3+a_d@ta_1s_M7_Fa40rite}`

## Challenge

Mark (from Meta) called me the other day and attached this photo. He told me he needed to remember what model camera he took his picture with. Could you help me?

**Handout:** `Mark-Zuckerberg.png` (offline challenge, no remote service).

## Recon

The challenge is a single PNG file. The flavour text is explicit: "what model camera he took his picture with" is a direct pointer to EXIF/XMP metadata embedded in the image. Digital photos routinely carry metadata blocks — EXIF (Exchangeable Image File Format) and XMP (Extensible Metadata Platform) — that record camera make, model, GPS coordinates, timestamps, and more.

Initial triage with `strings` on the PNG:

```
strings handout/Mark-Zuckerberg.png | grep -oE "boroCTF\{[^}]*\}"
```

This immediately returned the flag. A closer look at the raw XMP block inside the PNG confirmed exactly where it sat:

```xml
<tiff:Make>Sonya</tiff:Make>
<tiff:Model>boroCTF{M3+a_d@ta_1s_M7_Fa40rite}</tiff:Model>
```

The flag was embedded verbatim in the `tiff:Model` XMP field — the exact field that stores the camera model name.

## Vulnerability / key insight

**Image metadata as a steganography hiding spot.** PNG (and JPEG) files can carry structured metadata in EXIF and XMP blocks that is invisible when you simply view the image but is trivially readable with any metadata tool. Challenge authors commonly embed flags in EXIF fields such as:

- `tiff:Model` / `tiff:Make` — camera make/model
- `Exif.Photo.UserComment` — free-text comment
- GPS fields (`GPSLatitude`, `GPSLongitude`) — as coordinate-encoded data or even raw text
- `XMP:Description`, `IPTC:Caption`, etc.

The challenge title ("Mark Zuckerburg" / "Meta") is a double pun: Meta (Facebook's parent company) = metadata. The text "what model camera" is a one-word hint pointing directly at the `tiff:Model` field.

**General technique:** for any Forensics challenge involving an image file, metadata inspection is the mandatory first step before attempting steganography tools. The priority order is:

1. `strings <file>` — catches anything that is printable ASCII anywhere in the file, including inside metadata packets.
2. `exiftool <file>` — structured EXIF/XMP/IPTC parsing, field by field.
3. `binwalk <file>` — hidden embedded files or appended data.
4. Pixel-level steganography tools (`zsteg`, `stegsolve`, `steghide`) — only if metadata and structure checks come up empty.

This challenge lived entirely at step 1 (and step 2 for confirmation).

## Exploitation

No exploit in the traditional sense — this is pure metadata reading.

**Method 1 — `strings` (what was used):**

```bash
strings handout/Mark-Zuckerberg.png | grep -oE "boroCTF\{[^}]*\}"
# boroCTF{M3+a_d@ta_1s_M7_Fa40rite}
```

**Method 2 — `exiftool` (cleaner, shows the field name):**

```bash
exiftool handout/Mark-Zuckerberg.png | grep -i model
# Camera Model Name              : boroCTF{M3+a_d@ta_1s_M7_Fa40rite}
```

**Method 3 — raw XMP grep:**

```bash
strings handout/Mark-Zuckerberg.png | grep tiff:Model
# <tiff:Model>boroCTF{M3+a_d@ta_1s_M7_Fa40rite}</tiff:Model>
```

All three methods converge on the same result. There is no solve script beyond a one-liner; the flag is directly readable from the file without any encoding, cipher, or decoding step.

## Flag & lesson

```
boroCTF{M3+a_d@ta_1s_M7_Fa40rite}
```

**Why it worked:** the flag was embedded literally in the XMP `tiff:Model` metadata field of the PNG. No obfuscation beyond hiding in an overlooked file section.

**Lesson:** always inspect image metadata before reaching for steganography tools. `strings` is a 2-second check that catches plaintext flags anywhere in a binary file. The challenge title/description almost always contains the hint — "camera model" = `tiff:Model` is about as explicit as it gets.
