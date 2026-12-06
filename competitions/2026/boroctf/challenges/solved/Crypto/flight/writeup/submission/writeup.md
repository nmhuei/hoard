# Flight — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{wIng1n'_!t}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge body is a sequence of Unicode dingbat codepoints rendered by the Microsoft Wingdings font. "Flight" hints at Wings → Wingdings. Using the known flag prefix `boroCTF{` as anchors, build a reverse map from rendered Unicode codepoints to keyboard characters (MS Office `char-msoffice` table, not the plain-Unicode Dingbats table). Extend the map to the 10 inner glyphs: `w I n g 1 n ' _ ! t`. Result: `boroCTF{wIng1n'_!t}` — leetspeak "wingin' it".

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt (attempt-claude-02); estimated ~15–20 min.

## 4. Steering / particular prompts (chain of thought)

"dark, darker, yet darker" + symbol glyphs → symbol font substitution → Wingdings. Key steering: prefer the `char-msoffice` attribute from transpect/fontmaps `Wingdings.xml` over community tables; validate every resolution against all 9 flag-prefix anchors before committing to the inner decode. Ambiguous-glyph callout: `I` is capital letter I (raised-hand glyph, Wingdings key 0x49), `1` is digit one (open-file-folder glyph, key 0x31), `!` is the pencil glyph (key 0x21).
