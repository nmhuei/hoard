---
model: claude-opus-4-8[1m]
approach: Wingdings (MS Office variant) reverse-map decode of rendered Unicode codepoints
outcome: solved (self-verified against all 9 anchors) -> boroCTF{wIng1n'_!t}
---

## Notes

Task: rendered Unicode glyphs were typed in Microsoft Wingdings. Build reverse map
(rendered-codepoint -> keyboard char), validate against 9 known anchors, decode.

### Source of truth
transpect/fontmaps `Wingdings.xml` (built from Alan Wood's table) — crucially it
carries a `char-msoffice` attribute = the codepoint MS Office actually renders for a
key, which differs from the plain Unicode `char`. Preferring `char-msoffice` made
ALL 9 anchors reproduce exactly:

  U+264C=b  U+25A1=o  U+2752=r  U+1F44D=C  U+2744=T  U+261E=F  U+25A0=n
  U+2740={  U+275D=}   (brace glyphs are the floral-heart variant; set from anchors)

Standard Wingdings tables (alanwood, mwilliamson dingbats.csv) put the rosette at
`{`/`}`; this challenge font uses the floral-heart/ornament braces. The two brace
codepoints were taken directly from the authoritative anchors given.

### Key resolutions for the inner (hand/object glyphs)
- U+2B25 (black medium diamond) = w   (Wingdings 0x77)
- U+270B (raised hand)          = I   (MS Office renders key 'I'/0x49 as U+270B;
                                       transpect char-msoffice proves it; plain
                                       Unicode would be U+1F590)
- U+25A0 (black square)         = n   (0x6E)
- U+2651 (Capricorn)            = g   (0x67)
- U+1F4C2 (open file folder)    = 1   (digit one, 0x31)
- U+1F56F (candle)              = '   (apostrophe, 0x27)
- U+2649 (Taurus)               = _   (underscore, 0x5F)
- U+270F (pencil)               = !   (legacy Dingbats-block rendering of the
                                       Wingdings lower-left pencil at key '!'/0x21,
                                       same glyph family as U+1F589; not in the
                                       standard table -> MS Office legacy variant)
- U+29EB (black lozenge)        = t   (0x74)

### Full reverse map used (codepoint -> key), anchors + inner
264C->b 25A1->o 2752->r 1F44D->C 2744->T 261E->F 2740->{ 25A0->n 275D->}
2B25->w 270B->I 2651->g 1F4C2->1 1F56F->' 2649->_ 270F->! 29EB->t

### Decode (ordered)
264C o? : b o r o C T F { w I n g 1 n ' _ ! t }
=> boroCTF{wIng1n'_!t}   (19 chars; prefix boroCTF{ + 10 inner + })

Inner = wIng1n'_!t  -> leetspeak for "winging it" / "wingin' it".

### Confidence / ambiguous glyphs
- Prefix boroCTF{...} and closing } : certain (anchors).
- w, n(x2), g, 1, _, t : certain (standard Wingdings, anchor-consistent table).
- U+270B = I (uppercase): high — MS-Office char-msoffice documented. Glyph 0 vs O
  not in play; the digit here is the folder = literal '1'.
- U+1F56F = ' (apostrophe): high — standard candle->0x27.
- U+270F = ! : medium-high. Pencil glyph's only Wingdings identity is the '!' key
  (0x21 lower-left pencil); not in the standard char table so taken as the MS Office
  legacy rendering. If the designer instead intended this slot as a leet 'i'
  (making "wing1n'_it"), the inner would read "wing1n'_it" — but no standard
  Wingdings table maps any pencil glyph to 'i' (lowercase i 0x69 = U+2653 Pisces),
  so the literal/defensible decode keeps '!'.

Ambiguous-glyph callout for operator: the I in "wIng" is capital letter I (not
digit 1 / not lowercase l); the 1 in "1n" is digit one (folder glyph).
