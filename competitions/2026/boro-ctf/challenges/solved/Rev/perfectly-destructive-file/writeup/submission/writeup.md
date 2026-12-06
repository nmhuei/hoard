# Perfectly Destructive File — Rev — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{0n1_F!le_I5_@11_it_tAke$}`

## 1. Solve script

`solve/attempt-claude-02/decode.py` — inflates every FlateDecode stream in the PDF and prints
decompressed content; the base64 flag string is read from the output and decoded manually.
Curated copy in `writeup/submission/solve/decode.py`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The handout `financial_report` is a PDF with a single zlib-compressed object stream (ObjStm,
FlateDecode). Inflating it reveals 7 PDF objects, including two JavaScript actions. One is a
decoy alert ("not making it that easy"); the other stores `encoded = "<base64>"`. Base64-decoding
that string gives the flag directly. No execution required — pure static analysis: inflate the
stream with Python's `zlib`, read the decompressed text, decode one base64 value.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (main loop; attempt-01 errored on AUP false-positive and was killed).
Time: ~10 min (including the failed attempt-01).

## 4. Steering / particular prompts

`strings` found no plaintext flag, so pivoted to inflating the PDF's FlateDecode ObjStm with
`zlib.decompress`. Spotted two JavaScript objects; ignored the decoy `app.alert` button and
found the real payload in the `encoded` base64 variable of the second JS action.
