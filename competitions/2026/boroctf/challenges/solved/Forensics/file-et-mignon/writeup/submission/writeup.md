# File-et Mignon — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}`

## 1. Solve script

`solve/extract_flag.py` — reads the GNU sparse tar member's sparse map, seeks to each logical offset, and concatenates the 8 five-byte fragments.

## 2. TL;DR — vuln + how to solve (≤100 words)

The 344-byte handout is a gzip-compressed GNU sparse tar. The lone member claims a 10 TB logical size but contains only eight 5-byte data blocks at offsets 1024, 5120, … 29696 (step $\Delta = 4096$). Each block holds one fragment of the flag. Rather than extracting the giant sparse file to disk, use Python's `tarfile` module: iterate `member.sparse` for `(offset, size)` pairs, `seek()` to each offset via `extractfile()`, read 5 bytes, and concatenate. Result: `boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (claude-opus-4-8, 1M context). Time: ~10 min (1 attempt).

## 4. Steering / particular prompts (chain of thought)

Title pun ("file-et" → GNU sparse file) + hint "don't bite off more than you can chew" → immediately flagged as a sparse-tar challenge. Approach: decompress to raw tar, inspect GNU sparse map in header, read raw data blocks in offset order rather than materialising the 10 TB extent. No dead ends.
