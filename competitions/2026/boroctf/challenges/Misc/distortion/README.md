# Distortion  ·  Misc · 100 pts

## Challenge

I swear I've seen this logo before... or at least a rendition of it. That's it! The owner gave me money!

Remote: None (offline).

## Handout

- `Logo.png` (185.0 KB)

## Analysis

Full PNG stego sweep (chunks/strings/binwalk/zsteg/all bit-planes/FFT/residual/median-noise/JPEG-blockiness) all negative — no embedded digital payload; the distortion is broadband recolor noise. Challenge reduces to reverse-image identification of a recolored brand logo (coral K + left double-chevron + blue star) where "the owner gave me money" disambiguates a platform/company. **Stuck at comp close:** needs browser reverse-image search (Lens/Yandex/TinEye) + human brand recognition to name the logo — not achievable with Read+curl, and guessing was forbidden.
