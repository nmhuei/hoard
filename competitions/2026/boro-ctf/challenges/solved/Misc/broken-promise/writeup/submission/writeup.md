# Broken Promise — Misc — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{s0rry_w1sh_w3_c0uld_g0_t0_th3_m00n_t0g3th3r}`

## 1. Solve script

Manual solve — no script. See `solve/README.md` and `writeup/archive/writeup.md` for the full walkthrough. A reference decoder is in `writeup/submission/solve/decode_zwc.py`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge username "SandevastedMoonboy" leads to a Reddit account (u/SandevastedMoonboy). A single post in r/Edgerunners contains 416 invisible zero-width characters (U+200B = 0, U+200C = 1) hidden immediately after "Just". Grouping into 8-bit sequences and converting to ASCII decodes the flag. The Google Drive link in the post is a red herring.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min.

## 4. Steering / particular prompts (chain of thought)

Pivoted on the handle "SandevastedMoonboy" as a Cyberpunk: Edgerunners reference, searched Reddit. reddit.com was 403-blocked; used a Redlib mirror to read the raw post. Spotted the zero-width character cluster after "Just" by filtering Unicode format category `Cf`; decoded U+200B/U+200C as 0/1 bits in 8-bit groups. Ignored the Google Drive link after identifying it as a red herring.
