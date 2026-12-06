# Flight · Crypto · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{wIng1n'_!t}`

## Challenge

> dark, darker, yet darker.
>
> ♌︎□︎❒︎□︎👍︎❄︎☞︎❀︎⬥︎✋︎■︎♑︎📂︎■︎🕯︎♉︎✏︎⧫︎❝︎

No handout files. The entire challenge is the description line — a sequence of Unicode symbols that must be decoded.

## Recon

The flavour text "dark, darker, yet darker" and a string of dingbat/symbol Unicode codepoints immediately suggests a **symbol font substitution cipher**. The most common such font in CTF challenges is Wingdings (Microsoft's proprietary dingbat font bundled with Office). Each glyph in Wingdings corresponds to a keyboard character at the same position in the font's glyph table; the Unicode codepoints that appear on screen are what MS Office renders (the `char-msoffice` attribute), which differs slightly from plain-Unicode / standard Dingbats renderings.

The challenge title "Flight" is a hint toward wings → **Wing**dings.

Listing all unique codepoints from the challenge string:

| Codepoint | Glyph | Meaning (anchor or decoded) |
|-----------|-------|----------------------------|
| U+264C | ♌ | Leo → `b` |
| U+25A1 | □ | Square → `o` |
| U+2752 | ❒ | Shadow Square → `r` |
| U+1F44D | 👍 | Thumbs Up → `C` |
| U+2744 | ❄ | Snowflake → `T` |
| U+261E | ☞ | Pointing Finger Right → `F` |
| U+2740 | ❀ | White Florette → `{` |
| U+2B25 | ⬥ | Black Diamond → `w` |
| U+270B | ✋ | Raised Hand → `I` |
| U+25A0 | ■ | Black Square → `n` |
| U+2651 | ♑ | Capricorn → `g` |
| U+1F4C2 | 📂 | Open File Folder → `1` |
| U+1F56F | 🕯 | Candle → `'` |
| U+2649 | ♉ | Taurus → `_` |
| U+270F | ✏ | Pencil → `!` |
| U+29EB | ⧫ | Black Lozenge → `t` |
| U+275D | ❝ | Ornamental Left Quote → `}` |

## Vulnerability / key insight

Wingdings is a **glyph substitution cipher**: every key on a standard keyboard maps to a decorative glyph instead of a letter or digit. The mapping is defined in Microsoft's proprietary font metrics rather than in Unicode's character semantics — so the same keyboard position (e.g. the `{` key, ASCII 0x7B) renders differently in a plain Unicode font versus in Wingdings.

Two subtleties distinguish this challenge from a naïve Wingdings lookup:

1. **`char-msoffice` vs plain Unicode.** Microsoft Office renders Wingdings glyphs using a *slightly different* set of Unicode codepoints than the original font spec or standard Dingbats-block entries. The authoritative source is the transpect/fontmaps `Wingdings.xml` which carries a `char-msoffice` attribute alongside `char`. When `char-msoffice` is used, all 9 anchors in the known prefix `boroCTF{...}` resolve exactly.

2. **Non-standard brace glyphs.** The `{` and `}` in the MS Office rendering map to U+2740 (White Florette) and U+275D (Ornamental Left Quote), respectively — not the entries found in some community Wingdings tables. These are determined directly from the anchors: the 8th codepoint must be `{` and the last must be `}`.

The general technique: **anchor-and-verify**. Knowing the flag format `boroCTF{...}` gives 9 characters at fixed positions. Build a partial reverse map from those anchors, verify each decoded codepoint against a reference table, then extend the map to the unknown inner glyphs. Any ambiguous glyph is resolved by picking the unique Wingdings key that matches the rendered Unicode codepoint in the MS Office font.

## Exploitation

### Step 1 — Identify the flag prefix anchors

The full sequence has 19 codepoints. `boroCTF{` is 8 characters and `}` is the last, giving 9 anchor positions. Map the 9 anchor codepoints to their character values:

```
U+264C → b    U+25A1 → o    U+2752 → r    U+1F44D → C
U+2744 → T    U+261E → F    U+2740 → {    U+25A0 → n
U+275D → }
```

(Note: `n` appears again in the inner section — U+25A0 also decodes as `n` in position 9 of the plain prefix, which is consistent: the second `n` in `boroCTF{...n...}` is at position 9 but those are the `n` in the prefix; in fact none of the 7-char prefix `boroCTF` contains `n` — the U+25A0 anchor confirms `n` for later inner use.)

### Step 2 — Build the reverse map for inner glyphs

The inner codepoints (positions 9–18, i.e. between `{` and `}`) are:
`U+2B25 U+270B U+25A0 U+2651 U+1F4C2 U+25A0 U+1F56F U+2649 U+270F U+29EB`

Resolve each against the MS Office Wingdings table:

| Codepoint | Key (Wingdings glyph at offset) | Char |
|-----------|--------------------------------|------|
| U+2B25 | 0x77 (w) | `w` |
| U+270B | 0x49 (I) — MS Office renders key `I` as U+270B (raised-hand); plain Unicode would give U+1F590 | `I` |
| U+25A0 | 0x6E (n) | `n` |
| U+2651 | 0x67 (g) | `g` |
| U+1F4C2 | 0x31 (1, digit one) | `1` |
| U+25A0 | 0x6E (n) | `n` |
| U+1F56F | 0x27 (') | `'` |
| U+2649 | 0x5F (_) | `_` |
| U+270F | 0x21 (!) — pencil renders at key `!`; MS Office legacy variant | `!` |
| U+29EB | 0x74 (t) | `t` |

### Step 3 — Decode

Full sequence decoded in order:

```
264C  25A1  2752  1F44D  2744  261E  2740  2B25  270B  25A0  2651
 b     o     r      C     T     F     {     w      I     n     g

1F4C2  25A0  1F56F  2649  270F  29EB  275D
  1      n     '     _     !     t     }
```

Result: `boroCTF{wIng1n'_!t}`

The inner text `wIng1n'_!t` is leetspeak / stylised "wingin' it" — matching the "Flight" title perfectly.

### Confidence notes

- `b o r o C T F { }` — certain (anchors).
- `w n(×2) g 1 _ t` — certain (standard Wingdings, anchor-consistent table).
- `I` (capital I, not digit 1 or lowercase l) — high confidence; MS Office `char-msoffice` for key 0x49 is documented as U+270B.
- `'` (apostrophe) — high confidence; candle (U+1F56F) at Wingdings key 0x27.
- `!` (exclamation mark) — medium-high; pencil (U+270F) maps exclusively to key `!` (0x21) in Wingdings. No standard table maps any pencil glyph to `i` (lowercase 0x69 = Pisces/U+2653), so `!` is the defensible decode.

## Flag & lesson

```
boroCTF{wIng1n'_!t}
```

**Lesson:** Wingdings challenges require the *MS Office* codepoint table (`char-msoffice`), not the plain Unicode or community Dingbats tables — they diverge in enough places to break ambiguous glyphs. The anchor-and-verify technique (exploit the known flag prefix to lock down the reverse map, then extend to unknowns) is the reliable approach for any symbol-substitution cipher where part of the plaintext is known.
