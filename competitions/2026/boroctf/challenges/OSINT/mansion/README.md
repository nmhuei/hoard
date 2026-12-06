# Mansion  ·  OSINT · 100 pts

## Challenge

Who made this build?

flag format: boroCTF{build_maker}

Remote: None (offline).

## Handout

- `Mansion.png` (1.2 MB)

## Analysis

`Mansion.png` is a night Minecraft render (shaders) of an ornate symmetric Baroque/Renaissance megabuild (Conquest-Reforged-style). File analysis fully negative across two attempts: PNG chunks only IHDR/sRGB/gAMA/pHYs/IDAT/IEND (no tEXt/iTXt/zTXt/EXIF), 0 trailing bytes after IEND, LSB ~natural noise (no stego), strings = zlib noise. Extreme gamma/brightness reveals the full mansion but NO watermark/signature/text anywhere.

**Stuck at comp close:** pure reverse-image-search task (flag = the builder's username), and headless tools can't reverse-image-search; no browser run was made on `Mansion.png` via Yandex/Google Lens/TinEye, so the build's maker was never identified.
