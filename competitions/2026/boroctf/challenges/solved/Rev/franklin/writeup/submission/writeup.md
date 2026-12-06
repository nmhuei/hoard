# Franklin — Rev — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{fR4nkl1n_f0n7}`

## 1. Solve script

`solve/solve_franklin.py` — dumps all GSUB ligature rules from the font and decodes glyph names to chars.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout `Franklin` is a TrueType font (DejaVu Sans base), not an executable. Inspecting its GSUB table with `fontTools` reveals a single ligature rule whose 22-glyph input sequence spells the flag: `b·o·r·o·C·T·F·{·f·R·4·n·k·l·1·n·_·f·0·n·7·}` → collapsed to one `*` glyph when rendered. Translating numeric/punctuation glyph names (`four`, `braceleft`, etc.) to characters gives `boroCTF{fR4nkl1n_f0n7}` ("franklin_font" in leetspeak).

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min.

## 4. Steering / particular prompts

Identified the file as a TrueType font via `file`. Recognised GSUB ligature tables as the standard CTF font hiding spot. Ran a one-liner `fontTools` dump inside the sandbox — single rule, flag decoded immediately from glyph-name sequence.
