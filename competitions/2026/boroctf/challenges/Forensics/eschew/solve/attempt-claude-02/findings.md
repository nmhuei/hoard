---
model: claude-opus-4-8[1m]
approach: The thin diagonal "waveform" is actually ITALIC CURSIVE TEXT; rotate band to baseline-horizontal, squish horizontally to merge AA stripes, read cursive flag.
outcome: BREAKTHROUGH - reads "boroCTF{ ... is ... }" (cursive). Start "boroCTF{" + middle "is" legible; middle/end words not character-exact at ~13px cursive res -> needs_browser (human reads clean image / IDs font). Did NOT fabricate.
---

## Notes
attempt-01 wrongly called this a 1-D audio waveform. It is rotated/sheared cursive TEXT; the per-column "stripes" are render anti-aliasing, not samples.

Repro: supersample 8-12x -> PIL rotate -(180-116.48) (principal axis 116.48deg -> horizontal) -> crop ink bbox (~13px native tall band) -> squish width to ~180-220px (averages out AA stripes, reveals glyphs) -> mild contrast. See solve.py + smooth_180.png / wide200.png / fang_116.48.png / s_a,s_b,s_c.png.

Legible: start "boroCTF{", middle "is", end word + "}". Shape: boroCTF{<word> is <word>}.
Operator: open smooth_180.png in a viewer, read cursive flag. Do not guess-submit.

Dead ends (negative): PNG chunks/strings (only XMP Orientation=1), append/binwalk, channels/alpha/LSB/zsteg, image-as-raw-audio spectrogram, waveform FFT/zero-crossing/Morse-gaps, flip/flop overlay (=X).
