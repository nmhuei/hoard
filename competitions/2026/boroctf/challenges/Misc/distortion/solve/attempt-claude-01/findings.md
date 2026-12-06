---
model: claude-opus-4-8[1m]
approach: PNG stego triage (chunks/strings/binwalk/zsteg/bit-planes/FFT/residual/median-noise) + logo-OSINT riddle analysis
outcome: needs_browser — no extractable digital payload; reduces to reverse-image identification of a distorted logo
---

## Notes

Challenge: "Distortion" (Misc, 100pts, offline). Handout = Logo.png (472x466 RGBA).
Riddle: "I swear I've seen this logo before... or at least a rendition of it. That's it! The owner gave me money!"

### Image content
Recolored/distorted brand logo: coral/red stylized K, large black double-chevron pointing left ("<<" / rewind glyph), small blue 5-pointed star (cyan outline), on periwinkle-blue (108,139,233) background.

### Stego triage — ALL NEGATIVE
- Chunks: IHDR/sRGB/gAMA/pHYs/3xIDAT/IEND. No trailing data, no tEXt/zTXt/iTXt.
- strings -n4 / binwalk: only the zlib IDAT stream. No flag/url/text.
- Alpha: flat 255, no payload.
- zsteg -a: only random false positives, no clean message.
- All 8 bit-planes x RGB inspected: structured-looking noise but no text/QR/second-image (bottom-right "chars" = pareidolia, confirmed via 4x zoom).
- FFT magnitude (per-channel + L): no hidden text.
- Residual vs base palette: only edge artifacts (mag mean 17.5), broadband.
- Median-filter noise (per channel + L): edges + random noise; faint periodic hatching in dark-chevron region = upscaling ringing, not a signal.
- JPEG 8x8 blockiness test: negative — distortion is broadband random noise, not JPEG re-save.

Conclusion: NO embedded/extractable digital payload. Image is a noisy recolored rendition of a real logo. Challenge reduces to riddle = identify the original logo; flag derives from that brand identity. "The owner gave me money" = disambiguating clue (a platform/company whose owner literally pays people).

### Why needs_browser
Needs reverse-image search (Google Lens / TinEye / Yandex) on the K + double-chevron + blue-star mark, or human brand recognition. Not achievable with Read+curl. Guessing a flag is forbidden.

### Leads for the operator (browser)
1. Reverse-image-search handout/Logo.png (and a de-noised/recolored version) on Google Lens, Yandex Images, TinEye.
2. Candidate K+left-chevron logo families: Kuda Bank (purple K-chevron), Kick (streamer payouts), KuCoin, Konami, Kraken; plus blue-star K logos.
3. "Owner gave me money" => a platform/company that pays its users/streamers (e.g. Kick) OR a bank (gives you money). Pair brand name with boroCTF flag wrapper.
4. Try color-correcting toward likely originals (periwinkle bg + coral K is the distortion) before reverse-searching.
