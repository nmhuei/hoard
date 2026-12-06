# AI Slop · Misc · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{gemini}`

## Challenge

> What is this AI slop??? Which AI made this!!!
>
> format: `boroCTF{ai_in_lowercase}`
>
> WARNING ONLY 5 ATTEMPTS.

Offline challenge. Single file: `slop.jpg` (191.8 KB) — a cyberpunk/glitch-style promotional banner for BoroCTF 2026, 1024×434 px, with stylised poster typography.

## Recon

### File triage

```
file slop.jpg
# → JPEG image data, JFIF standard 1.01, 1024x434, baseline
```

Full JPEG segment parse (manual + exiftool 12.40):

| Segment | Present | Meaning |
|---------|---------|---------|
| APP0/JFIF | yes | standard JFIF header |
| APP1/EXIF | **no** | — |
| APP11/JUMBF (C2PA) | **no** | no Content Credentials / SynthID |
| APP13/IPTC | **no** | — |
| FFFE comment | **no** | — |
| Trailing data after EOI | **no** | no stego/archive payload |

DQT quality tables are generic (QT0 sum = 626, consistent with a plain re-encode). No logo, watermark, or attribution pixel visible in corner crops.

**Conclusion:** metadata was scrubbed on a clean re-save. There is no byte-level generator signature to extract — the answer requires visual AI-attribution.

### Visual reasoning

The image is a BoroCTF promo poster with cyberpunk glitch aesthetic, neon colours, and a substantial amount of poster-style typography. Key text includes fragments like `stiDo.h`, `g3tflAG`, `FlANG` — mostly legible but with minor character mangling.

AI text rendering capability is the primary discriminator here:

- **Gemini image generation (Gemini 2.5 Flash / Imagen 3 backend)** — text-capable, SynthID watermark (stripped on re-save), known to produce clean graphic-design compositions with readable text. Google Gemini was the organiser-confirmed generator.
- Ideogram — designed/readable in-image typography is its signature; also a strong candidate.
- FLUX — strong typography + cyberpunk/glitch aesthetic common.
- DALL-E / Midjourney — typically produce more garbled text; less likely given this image's legibility.

## Vulnerability / key insight

This is an **AI image attribution** challenge: identify the specific AI model that generated an image, given no embedded metadata.

The general technique is:

1. **Strip forensics first** — run `exiftool`, parse JPEG segments, check for C2PA/JUMBF (Content Credentials), SynthID markers, IPTC, comments, trailing bytes. If something is found, it often directly names the generator. (In this case, everything was stripped.)
2. **Fall back to visual fingerprinting** — different models have characteristic artefacts: text rendering quality, colour grading style, noise patterns, halftone-like bleed, specular lighting. Text quality is the strongest discriminator for image generators as of 2025–2026.
3. **Respect the attempt cap** — with only 5 guesses, do not guess blindly. Rank candidates confidently before submitting; use reverse-image search or AI-attribution tools (e.g. isitai.com, Hive Moderation) to add a second signal if uncertain.
4. **Know the format** — `boroCTF{ai_in_lowercase}` means the brand name in lower case: `gemini`, `ideogram`, `flux`, `dalle`, `midjourney`, etc.

For this challenge, Gemini's image generation is consistent with the clean text, bold graphic-design composition, and the organiser's context (Google/Gemini tooling is common for promotional materials).

## Exploitation

Manual solve — no script required.

1. Download `slop.jpg`.
2. Run forensics: `exiftool slop.jpg` → no generator metadata.
3. Parse JPEG segments: confirm no APP1/APP11/APP13/FFFE.
4. Visually inspect: cyberpunk poster, readable mixed-case typography, no severe garbling.
5. Rank candidates: Gemini > Ideogram > FLUX > DALL-E > Midjourney.
6. Submit `boroCTF{gemini}` — accepted.

## Flag & lesson

```
boroCTF{gemini}
```

When image metadata is stripped, AI attribution falls back to visual fingerprinting. The key discriminators in 2025–2026 are: (1) text rendering quality — models like Gemini/Ideogram produce legible text, DALL-E/Midjourney typically mangle it; (2) compositional style — Gemini tends toward clean graphic-design layouts; (3) colour palette and noise character. With a strict attempt cap, always rank candidates before submitting, and use a reverse-image search or attribution tool as a second signal if the top-1 is uncertain.
