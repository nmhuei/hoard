# Eschew  ·  Forensics · 100 pts

## Challenge

My image is flipped and flopped :(.

Remote: None (offline).

## Handout

- `eschew.png` (20.4 KB)

## Analysis

**Stuck at comp close:** The thin diagonal smear in `eschew.png` was identified as rotated/sheared **italic cursive text** (the per-column "stripes" are render anti-aliasing, not waveform samples — attempt-01's "1-D audio waveform" reading was wrong). De-rotating the principal axis (~116.48°) to horizontal and squishing width to merge the AA stripes makes the cursive legible as `boroCTF{<word> is <word>}` — start `boroCTF{` and the middle word `is` are clearly readable. Blocked on the remaining words: at ~13px native cursive resolution they are not character-exact from the recovered image, so the exact flag could not be confirmed without a human reading the clean render / identifying the font. No flag verified (not fabricated).
