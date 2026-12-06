# Franklin · Rev · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{fR4nkl1n_f0n7}`

## Challenge

> A customized idea by me, about me, with me, for you.

Offline challenge — no remote service. A single handout file named `Franklin` (695.1 KB).

## Recon

Running `file Franklin` reveals it is **not** an executable:

```
Franklin: TrueType Font data
```

The file is a TrueType font. Inspecting the name table with `fontTools` (or any font editor) shows the underlying typeface is **DejaVu Sans** — but the challenge description says it is "customized by me, about me". The customization must be in the font's OpenType tables.

The natural place to hide data in a font is the **GSUB** (Glyph Substitution) table, which describes rules for swapping one sequence of glyphs for another (e.g. ligatures, contextual alternates). Dumping all GSUB lookups is a one-liner with `fontTools`.

## Vulnerability / key insight

Fonts support **ligature substitution** (`liga` feature): a sequence of glyphs is replaced by a single combined glyph when rendered together. For example, "fi" is classically replaced by an "fi" ligature. This is a standard OpenType mechanism, but it can be abused to encode arbitrary information: define a ligature whose *input sequence* is the flag itself. Anyone rendering that string in the font sees a collapsed single glyph (`*` here), but the substitution rule in the binary GSUB table contains the full character sequence in plaintext.

General technique: **when a challenge handout is a font, always dump GSUB ligature tables** — it is a recurring CTF hiding place for flags and secret strings.

## Exploitation

Install `fontTools` and print every ligature rule:

```python
from fontTools.ttLib import TTFont

f = TTFont("handout/Franklin")
for lk in f["GSUB"].table.LookupList.Lookup:
    for st in lk.SubTable:
        if hasattr(st, "ligatures"):
            for first, ligs in st.ligatures.items():
                for lg in ligs:
                    print(first, lg.Component, "=>", lg.LigGlyph)
```

Output (single rule):

```
b ['o', 'r', 'o', 'C', 'T', 'F', 'braceleft', 'f', 'R', 'four',
   'n', 'k', 'l', 'one', 'n', 'underscore', 'f', 'zero', 'n',
   'seven', 'braceright'] => asterisk
```

The ligature first glyph is `b`; the component sequence spells out the rest of the flag using glyph names. Translating glyph names to characters:

| Glyph name   | Character |
|--------------|-----------|
| `braceleft`  | `{`       |
| `braceright` | `}`       |
| `underscore` | `_`       |
| `four`       | `4`       |
| `one`        | `1`       |
| `zero`       | `0`       |
| `seven`      | `7`       |

Concatenating: `b` + `oro` + `CTF` + `{` + `fR` + `4` + `nkl` + `1` + `n` + `_` + `f` + `0` + `n` + `7` + `}` = **`boroCTF{fR4nkl1n_f0n7}`** — "franklin_font" in leetspeak, referencing both the challenge name and the font challenge itself.

Sandbox reproduction (one-liner in `sandbox/box`):

```bash
./sandbox/box competitions/boroctf/challenges/Rev/franklin bash -lc '
pip install fonttools >/dev/null 2>&1
python3 -c "
from fontTools.ttLib import TTFont
f=TTFont(\"/work/handout/Franklin\")
for lk in f[\"GSUB\"].table.LookupList.Lookup:
  for st in lk.SubTable:
    if hasattr(st,\"ligatures\"):
      for first,ligs in st.ligatures.items():
        for lg in ligs:
          print(first,lg.Component,\"=>\",lg.LigGlyph)
"'
```

There is exactly one ligature rule; its 22-component sequence decodes exactly to the flag.

## Flag & lesson

```
boroCTF{fR4nkl1n_f0n7}
```

**Lesson:** a file `file` identifies as a font deserves the same immediate table-dump treatment that an ELF gets from `strings`/decompile. OpenType GSUB ligature tables are a low-effort, non-obvious hiding spot: the flag lives in the *input* side of a substitution rule, invisible to anyone who merely renders the font but trivially readable to `fontTools` in one line. Always check GSUB/GPOS on font-based challenges.
