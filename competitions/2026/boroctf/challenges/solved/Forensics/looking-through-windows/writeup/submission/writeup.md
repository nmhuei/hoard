# Looking through Windows — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{f!l3_f0r3nsics_FTW!!}`

## 1. Solve script

`solve/rockyou_run.py` — pure-Python ZipCrypto cracker; feed it `rockyou.txt` to recover the zip password and print the flag. `solve/zipcheck.py` is the supporting ZipCrypto implementation used for validation / small-wordlist tests.

Prerequisite: extract `flag.zip` from the VHD first (see step-by-step below or `writeup/archive/writeup.md`).

## 2. TL;DR — vuln + how to solve (≤100 words)

The VHD contains an NTFS partition with `flag.zip` deleted to the Recycle Bin. SleuthKit (`fls`/`icat` at sector offset 128) recovers the `$R` content file intact. The zip is ZipCrypto-encrypted with Store compression (29 bytes plaintext) — too short for bkcrack's known-plaintext attack (needs ≥12 bytes; only 8 are known). Password dictionary search against `rockyou.txt` with a CRC high-byte prefilter finds `forget92936281` in ~16 minutes pure Python; decrypting gives the flag directly.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Two attempts: attempt-claude-01 stalled on bkcrack (false-positive keys, wrong path); attempt-claude-02 pivoted to dictionary cracking and solved it. Total wall-clock time: ~35–40 min across both attempts.

## 4. Steering / particular prompts (chain of thought)

Key pivot: recognise that 8 known plaintext bytes (the flag prefix `boroCTF{`) is below bkcrack's 12-byte minimum, and that ZipCrypto + Store on a short file is a dictionary problem, not a KPA problem. The prefilter (`hdr[11] == CRC_high_byte`) rejects ~255/256 wrong passwords before the full decrypt, making pure-Python fast enough for rockyou. Passwords were tried as raw bytes (not decoded) to handle non-ASCII entries in rockyou.
