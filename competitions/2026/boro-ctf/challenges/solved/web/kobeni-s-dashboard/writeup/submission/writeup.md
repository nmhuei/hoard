# Kobeni's Dashboard — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Iv3_n3v3r_been_T0_sch00l_3ithEr}`

## 1. Solve script

`solve/reader16.py` — uploads a crafted SVG via `POST /upload`, receives the base64-encoded thumbnail PNG, thresholds the 16-bit grayscale output, crops to the text bounding box, and saves a readable PNG.

## 2. TL;DR — vuln + how to solve (≤100 words)

The upload handler uses the filename extension as an ImageMagick coder prefix (`ext:path`). Uploading `r.svg` forces the `svg:` coder; the SVG embeds `<image xlink:href="text:/flag.txt"/>`, causing ImageMagick to rasterise `/flag.txt` into the returned thumbnail. The output is a 16-bit grayscale PNG — naive 8-bit conversion blanks it out, so we threshold the raw `uint16` array at `<60000` to recover dark text on white background. A 4000×5000 canvas renders the flag line large enough to read directly.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 sessions (~attempt-claude-01 + attempt-claude-02); the first session identified the coder-abuse vector and brute-forced paths but failed on 16-bit PNG decoding; the second session fixed the threshold and landed the flag.

## 4. Steering / particular prompts

Key steering: check response headers for processor hints immediately on first load. Identified `X-Processor: ImageMagick` → pivoted to coder-abuse. Used `svg:` + `text:` href chaining rather than `url:` (blocked). Main dead-end: first attempt used naive `PIL.convert('L')` which collapsed the 16-bit grayscale to near-blank — fixed by treating the image as raw `uint16` and thresholding at 60000. Canvas size (`4000×5000`) was the other tuning knob — small canvases made glyphs illegible.
