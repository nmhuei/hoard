# The Shattered Needle — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{gr3p_1s_y0ur_b3st_fr13nd_f0r_1nc1d3nt_r3sp0ns3}`

## 1. Solve script

Manual solve — no script. See `solve/README.md` for the two-command solution.

## 2. TL;DR — vuln + how to solve (≤100 words)

`the_haystack.zip` unpacks to 100,000 text files (100 dirs × 100 subdirs × 10 files). All but 5 contain `"System nominal. Sector clear."` The flag is split into 5 fragments hidden at arbitrary paths, each tagged `[FLAG_FRAGMENT_N/5]`. Running `grep -r "FLAG_FRAGMENT" extract/` (or `grep -r "boroCTF" extract/`) returns all 5 hits instantly. Assembling fragments 1–5 in order gives the flag.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~5 min (unzip + one grep).

## 4. Steering / particular prompts

Anchor on the flag-format prefix (`boroCTF{`) or the structured anomaly tag (`FLAG_FRAGMENT`) — either makes `grep -r` trivially precise. No further steering needed; this is a direct T0 recursive-search solve.
