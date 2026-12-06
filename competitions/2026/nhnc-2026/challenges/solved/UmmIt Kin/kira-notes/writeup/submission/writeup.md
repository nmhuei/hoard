# Kira-Notes — UmmIt Kin

**Flag:** `NHNC{n0w_y0u_kn0w_h0w_t0_f0r3ns1c_0x00000Easyyyyyyyyy}`

## 1. Solve script
`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).
Requires a locally-fetched `of.img` (see script docstring for the Proton Drive URL — not bundled,
500 MB and re-downloadable) and `7z`/p7zip on PATH.

## 2. TL;DR (≤100 words)
The handout `places.sqlite` (Firefox history) leaked a Proton Drive share URL (share ID + the
client-side decryption fragment, which never reaches Proton's servers, only survives in the
browser's own history). The share held a disk image (`of.img`) with an embedded PNG clue
(`0x0Kira1337`) and a nested AES-encrypted ZIP carved by byte signature at offset `0x10980400`.
Decrypting with password `0x0kira1337` (lowercase) extracted `flag.txt`.

## 3. Model + time
GPT-5 Codex (`solve/attempt-codex-01`, single attempt/session). One solve session end-to-end,
covering: `places.sqlite` triage, Proton share enumeration/download, disk-image carving, and
password recovery via a small targeted guess list derived from the two visual clues.

## 4. Steering / prompts
None beyond the standard autonomous solve loop — no operator mid-flight hints were needed; the
session self-steered from history → share link → carved disk image → password clue without
external redirection.
