# Perfectly Destructive File · Rev · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{0n1_F!le_I5_@11_it_tAke$}`

## Challenge

> Subject: Urgent - John's computer is acting up again
>
> John said that he downloaded a financial report for this quarter, yet now his computer has a "virus".
> He says that all of his files suddenly have a weird double extension. Like they all have ".boroCTF"
> appended onto them.
>
> Can you help figure out what happened? Probably pirating video games again if you ask me.
>
> **Note** — This challenge does NOT contain any functional malware.

Offline challenge; no remote service. Single handout file: `financial_report` (1.1 KB).

## Recon

`file financial_report` identifies it as a PDF. The file is tiny (~1080 bytes) — a minimal
pypdf-produced PDF with compressed object streams.

`strings financial_report` yields no plaintext flag. There is one `/ObjStm` entry with
`/Filter /FlateDecode` and `/N 7`, indicating a zlib-compressed stream containing 7 PDF objects.

## Vulnerability / key insight

This is a **PDF steganography / hidden-payload** pattern: the flag is not stored in plaintext inside
the PDF but is encoded (base64) inside a `/JavaScript` action embedded in the compressed object
stream. Two distractors are planted to increase noise:

1. A `/JavaScript` action that pops `app.alert("Ya, I'm not making it that easy.")` when a button
   labelled "Click me for free flag!" is clicked — a deliberate decoy.
2. Arithmetic noise expressions in the same JS that look like an obfuscation layer but are irrelevant.

The real payload is a single base64 string assigned to a variable `encoded` in a second JavaScript
action:

```
encoded = "Ym9yb0NURnswbjFfRiFsZV9JNV9AMTFfaXRfdEFrZSR9"
```

Decoding this string with standard base64 yields the flag directly — no further obfuscation.

The general technique: **when a small binary hands you "nothing" from `strings`, look inside
compressed streams** (FlateDecode in PDFs, deflate in ZIPs, etc.). Inflate the stream, read
the decompressed content carefully for all embedded values, and do not be distracted by decoys.

## Exploitation

**Step 1 — confirm the file format**

```bash
file handout/financial_report
# financial_report: PDF document, version 1.7
```

**Step 2 — inflate the ObjStm with Python**

```python
import re, zlib

d = open("handout/financial_report", "rb").read()

for m in re.finditer(rb"stream\r?\n", d):
    s = m.end()
    e = d.find(b"endstream", s)
    raw = d[s:e].rstrip(b"\r\n")
    try:
        out = zlib.decompress(raw)
        print("=== STREAM @ %d, decompressed %d bytes ===" % (s, len(out)))
        print(out.decode(errors="replace"))
    except Exception as ex:
        print("decompress error:", ex)
```

The decompressed content reveals 7 PDF objects. Scanning the output by eye shows two JavaScript
objects. The second one contains:

```
var encoded = "Ym9yb0NURnswbjFfRiFsZV9JNV9AMTFfaXRfdEFrZSR9";
var decoded = encoded;
```

**Step 3 — base64-decode**

```bash
echo "Ym9yb0NURnswbjFfRiFsZV9JNV9AMTFfaXRfdEFrZSR9" | base64 -d
# boroCTF{0n1_F!le_I5_@11_it_tAke$}
```

Or in Python:

```python
import base64
print(base64.b64decode("Ym9yb0NURnswbjFfRiFsZV9JNV9AMTFfaXRfdEFrZSR9").decode())
# boroCTF{0n1_F!le_I5_@11_it_tAke$}
```

The full solve script (used in the winning attempt) is `solve/attempt-claude-02/decode.py`. It
inflates every stream in the PDF and prints the raw decompressed bytes, from which the base64
value is read directly.

## Flag & lesson

```
boroCTF{0n1_F!le_I5_@11_it_tAke$}
```

("only file is all it takes" — the flag text alludes to the PDF being the sole artifact needed.)

**Glyph note:** `0n1` (zero-n-one) `_F!le` (cap F, exclamation, lowercase l,e) `_I5` (cap I,
five) `_@11` (at-sign, one, one) `_it_tAke$` (cap A, dollar sign). Total: 33 characters inside
the braces.

**Lesson:** for tiny "mystery files" the first move is always `file` + `strings`; on a blank
`strings` result look for compressed containers (PDF ObjStm, ZIP, gzip). Inflate each stream and
read the decompressed content in full — CTF challenges routinely hide payloads one layer of
compression deep, sometimes with plaintext decoys to waste your time.
