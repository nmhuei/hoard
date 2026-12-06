# Johnny Boy — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{L@_R11pP3r;}`

## 1. Solve script

`writeup/submission/solve/crack_hmac.py` — Python WinZip AES-256 cracker (PBKDF2-HMAC-SHA1,
multiprocessing). Run: `python crack_hmac.py 'handout/*.zip' rockyou.txt` (swap wordlist for
chip-themed mutations on the last zip).

## 2. TL;DR — vuln + how to solve (≤100 words)

Four AES-256 zips whose filenames spell `USE JOHN THE RIPPER`. The sysadmin reused chip-themed
passwords (`chips` → `fishandchips` → `sunchips` → `chip!`). Standard tools (john 1.8.0 no-jumbo,
hashcat no-OpenCL under Rosetta) failed, so we implemented the WinZip KDF directly:
`PBKDF2-HMAC-SHA1(pw, salt, 1000, 2k+2)`, fast-rejected on the 2-byte verifier, confirmed with
the 10-byte HMAC tag. Cracked all four with rockyou + a chip-mutation wordlist; flag was in
`RIPPER.log`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 session (~2–3 attempts, custom Python cracker).

## 4. Steering / particular prompts (chain of thought)

Read the filenames first (`USE JOHN THE RIPPER` = the hint). When john/hashcat both failed in the
sandbox, pivoted to implementing PBKDF2 + HMAC-SHA1 directly in Python with `multiprocessing.Pool`
over rockyou chunks. After the first three passwords showed a chip theme, hand-crafted a
chip-mutation wordlist to crack the fourth zip and recover the flag from `RIPPER.log`.
