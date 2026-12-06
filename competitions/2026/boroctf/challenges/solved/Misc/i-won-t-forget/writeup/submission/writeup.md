# I Won't Forget — Misc — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Vladilena_Milizé}`

## 1. Solve script

`solve/carve.py` — carves the ZIP appended after `%%EOF` in the PDF, then extracts `REDACTED.txt` for manual lore analysis.

## 2. TL;DR — vuln + how to solve (≤100 words)

`report.pdf` has a ZIP appended after its `%%EOF` marker (`qpdf` flags "startxref far from EOF"). Carving on the `PK\x03\x04` magic yields `REDACTED.txt` — an in-universe Republic of San Magnolia MoD document listing the Spearhead Squadron callsigns (Undertaker, Wehrwolf, Laughing Fox, Snow Witch, Gunslinger) with `AUTHOR: [REDACTED], Primary Handler`. These callsigns identify the *86 -Eighty-Six-* Spearhead Squadron; their sole Handler is **Vladilena Milizé**. Flag requires capital letters and the accented é.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts, ~20 min total (first attempt submitted wrong casing/accent; second attempt landed the correct form).

## 4. Steering / particular prompts

Initial approach: `qpdf` damage warning → tail-byte inspection → magic-byte ZIP carve → read extracted text. Lore deduction from Spearhead Squadron callsigns to Vladilena Milizé was immediate. Key correction between attempt 1 and the verified solve: the platform requires the exact canonical spelling with capital V, capital M, and the accented `é` — plain ASCII `vladilena_milize` was rejected.
