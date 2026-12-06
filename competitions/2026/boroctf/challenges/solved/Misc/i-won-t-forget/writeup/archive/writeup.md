# I Won't Forget · Misc · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Vladilena_Milizé}`

## Challenge

> It seems the Republic tried to silence them, but nothing stays hidden forever.
> What is the full name of the author? Flag format: `boroCTF{first_last}`

One handout file: `report.pdf`. No remote service.

## Recon

`report.pdf` is a Google Docs export (Producer: Skia/PDF m150 Google Docs Renderer, PDF 1.4). One visible page styled as an in-universe **Republic of San Magnolia Ministry of Defense** document, themed around the manga/light-novel series *86 -Eighty-Six-*. The title of the PDF metadata is `republic_defense_report_q1`; the `/Author` field is absent.

Running `pdfinfo` on the file looks clean, but `qpdf` immediately raises a red flag:

```
qpdf: WARNING: file is damaged (not encrypted, not linearized);
                can't find startxref
                startxref was more than 1024 bytes before end of file
```

This warning means there is **data appended after the PDF's `%%EOF` marker** — a classic forensic-PDF trick. Examining the tail bytes confirms a ZIP file (`PK\x03\x04` magic) begins immediately after `%%EOF` at offset 699415.

## Vulnerability / key insight

**Appended-payload steganography in PDFs.** PDF parsers (and most readers) treat everything after `%%EOF` as garbage and stop there. A ZIP archive glued onto the end of a PDF is therefore invisible to a casual reader but trivially detectable via:

1. Tools that parse or validate the PDF cross-reference table (e.g. `qpdf`, `pdfinfo --verbose`), which flag that `startxref` is far from the actual end of the file.
2. A direct `grep`/`binwalk` search for the ZIP magic bytes `PK\x03\x04` (`\x50\x4b\x03\x04`).

The general lesson: **always check file size vs. expected PDF content size, and run `binwalk` or a magic-byte scan on any suspicious PDF.** The `qpdf` damage warning is a reliable tell.

Once the ZIP is carved out, the challenge becomes a **lore-identification puzzle** rather than a forensic-recovery one — the author field inside the document is literally `[REDACTED]`.

## Exploitation

### Step 1 — Detect and carve the appended ZIP

```python
#!/usr/bin/env python3
# writeup/submission/solve/carve.py
data = open("handout/report.pdf", "rb").read()
idx = data.find(b"PK\x03\x04")          # ZIP local-file header magic
if idx == -1:
    raise SystemExit("no ZIP found")
print(f"ZIP starts at byte offset {idx}")
open("appended.zip", "wb").write(data[idx:])
```

Run:
```
python3 carve.py       # prints: ZIP starts at byte offset 699415
unzip appended.zip     # extracts REDACTED.txt (3216 bytes)
```

### Step 2 — Read REDACTED.txt

The extracted file is an **internal Ministry of Defense transmission** (in-universe Republic of San Magnolia):

```
REPUBLIC OF SAN MAGNOLIA
MINISTRY OF DEFENSE — INTERNAL COMMAND TRANSMISSION
CLASSIFICATION: [REDACTED]
AUTHOR: [REDACTED], Primary Handler (First District Command)
...
SUBJECT: DEPRECIATION REPORT & OPERATIONAL INVENTORY OUTCOME —
         EASTERN FRONT, FIRST WARD (SPEARHEAD SQUADRON)
```

It lists five "M1A4 Processor" (i.e. 86 — the Eighty-Sixers) by tactical callsign:

| Callsign | Status |
|---|---|
| **Undertaker** | REQUISITIONED |
| Wehrwolf | SCRAPPED |
| Laughing Fox | SCRAPPED |
| Snow Witch | SCRAPPED |
| Gunslinger | SCRAPPED |

These are the exact callsigns of the core **Spearhead Squadron** from *86 -Eighty-Six-* by Asato Asato:

- **Undertaker** = Shinei Nouzen (Shin)
- Wehrwolf = Raiden Shuga
- Laughing Fox = Théoto Rikka
- Snow Witch = Anju Emma
- Gunslinger = Kurena Kukumila

### Step 3 — Identify the author

The document author is described as the **Primary Handler, First District Command** of the Spearhead Squadron. In the *86* universe this role belongs to **Vladilena Milizé** ("Lena" / "Handler One"), the white-haired Alba officer who serves as the Spearhead Squadron's sole sympathetic overseer.

### Step 4 — Flag format gotcha (CRITICAL)

The flag format is `boroCTF{first_last}`. Two non-obvious requirements:

1. **Capital V and capital M** — the name is a proper noun; the flag is `Vladilena_Milizé`, not `vladilena_milize`.
2. **Accented é** — the official romanisation of the character's surname retains the accent. The winning flag is:

```
boroCTF{Vladilena_Milizé}
```

An earlier attempt submitted `boroCTF{vladilena_milize}` (all-lowercase, no accent) and was rejected. The correct casing and diacritic matter — the platform does an exact-string comparison.

## Flag & lesson

`boroCTF{Vladilena_Milizé}`

**Lessons:**

1. **Always run `qpdf`/`binwalk`/`file` on every PDF handout** — the "file is damaged" or "startxref far from EOF" warning is a reliable signal that data is appended after `%%EOF`.
2. **Magic-byte carving is the standard recovery technique** — find `PK\x03\x04` (ZIP), `\x1f\x8b` (gzip), or other headers inside the raw bytes and slice from there; standard tools don't need a clean container.
3. **In lore-ID puzzles, a fully redacted field is intentional** — the puzzle is to deduce from context (callsigns, setting, role description) rather than recover bytes.
4. **Flag format strings are exact-match** — when a challenge involves a proper noun with diacritics, try the canonical spelling with accents and mixed case if the plain-ASCII version is rejected.
