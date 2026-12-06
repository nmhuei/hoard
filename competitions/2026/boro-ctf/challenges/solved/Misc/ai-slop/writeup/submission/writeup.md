# AI Slop — Misc — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{gemini}`

## 1. Solve script

Manual solve — no script. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`slop.jpg` is a 1024×434 cyberpunk poster with all EXIF/C2PA/IPTC metadata stripped (clean re-save, no SynthID or Content Credentials recoverable). Attribution is purely visual. Text rendering quality is the key discriminator: the image has mostly-legible stylised typography, consistent with Gemini image generation (Imagen 3 backend). Ranked Gemini above Ideogram and FLUX based on the clean graphic-design composition and readable text. Submitted `boroCTF{gemini}` — accepted on first attempt.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~10 min (forensic scan + visual ranking).

## 4. Steering / particular prompts

Full JPEG segment parse first (APP0/APP1/APP11/APP13/FFFE/EOI) to confirm zero recoverable metadata. With only 5 attempts, held off from guessing until visual candidates were ranked by text-rendering characteristic. Gemini was the confident top-1.
