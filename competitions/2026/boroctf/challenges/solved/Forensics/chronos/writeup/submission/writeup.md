# Chronos — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{c0mbobulat3_sp@gh3tti_nep0t1$m}`

## 1. Solve script

`solve/solve.py` — reads pre-extracted frame timestamps from `abstimes.txt` (generated via `tshark -r chronos.pcap -T fields -e frame.time_relative`), computes inter-packet deltas, maps short gaps (0.25 s) to `0` and long gaps (0.75 s) to `1`, prepends a sync bit, then decodes 8-bit MSB-first ASCII to recover the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The pcap encodes the flag as a timing covert channel: inter-packet gaps are either 0.25 s (bit 0) or 0.75 s (bit 1). No payload content matters. Extract frame timestamps with `tshark`, compute consecutive deltas, normalise by 0.25 s, map to bits, prepend one sync `0` to align byte boundaries, then decode 8-bit MSB-first ASCII. The bimodal inter-arrival time distribution is the immediate tell; the challenge title ("God of Time") confirms to look at timing, not content.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~15 min (one attempt).

## 4. Steering / particular prompts (chain of thought)

The title + hint ("bilingual" + "Chronos") directed attention to inter-packet timing rather than payload. Computed IAT histogram — clean bimodal at 0.25/0.75 s → binary encoding. Tried MSB-first 8-bit directly; the prepend-zero sync correction was found by observing the decoded output was shifted by one character.
