# Blackwall Protocol — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{s4nd3v1st4n_gh0st_1n_th3_m4ch1n3_8f92a}`

## 1. Solve script
`solve/solve.py` — parses the raw libpcap file, thresholds inter-packet deltas (150 µs → 0, 650 µs → 1), drops the first 7 bits for alignment, and decodes 8-bit MSB-first ASCII.

## 2. TL;DR — vuln + how to solve (≤100 words)
The `.bd` file is a libpcap capture with a timing covert channel: all UDP payloads are a fixed decoy string; the real data is encoded in inter-packet delays (~150 µs = 0, ~650 µs = 1). The hint script `bd_tuner.py` names the exact delays (`random.choice([0.15, 0.65])`). Parse the pcap manually, compute deltas, threshold to bits, skip the first 7 bits (alignment), decode 8-bit MSB-first ASCII, prepend `'b'` (leading char split across burst boundary) → flag.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (1M context). Time: ~1 solve attempt.

## 4. Steering / particular prompts (chain of thought)
Identified the covert-channel signal by noticing all payloads were identical decoys, then read `bd_tuner.py`'s `random.choice([0.15, 0.65])` comment as the direct threshold hint. Histogrammed $\Delta t$ values, found three clusters (jitter at ~10 µs, signal at ~150 and ~650 µs), extracted bits, and corrected for the split leading byte.
