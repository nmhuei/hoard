# Phantom — Misc — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{M1nd_th3_G4P}`

## 1. Solve script

`solve/solve.sh` — tshark one-liner that extracts TCP Timestamp TSval low bytes from the 21 exfil ACK packets and XORs each with 0x2a to recover the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The 34 MB PCAP contains 500 000 decoy SYN packets (payload `junk_traffic`) and 21 zero-payload ACK packets from the DB host to an external IP. Each ACK carries a TCP Timestamp option whose TSval low byte encodes one flag byte XORed with 0x2a. Filter to `tcp.flags==0x0010 && ip.dst==198.51.100.22`, extract `tcp.options.timestamp.tsval`, XOR each low byte with 0x2a → `boroCTF{M1nd_th3_G4P}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 solve session (attempt-claude-01).

## 4. Steering / particular prompts (chain of thought)

Filter out the SYN flood first; examine the statistical minority (21 ACK packets). Check all varying non-payload fields — the TCP Timestamp TSval stood out as the only per-packet delta on zero-payload packets. Try single-byte XOR keys when extracted bytes are non-ASCII; 0x2a (`*`) produced the flag.
