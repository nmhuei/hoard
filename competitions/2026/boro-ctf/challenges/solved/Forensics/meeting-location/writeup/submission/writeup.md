# Meeting Location — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Yas_Marina_Circuit}`

## 1. Solve script

Manual solve — see `solve/README.md`. Commands used: `tshark` filter + Python `base64` decode.

## 2. TL;DR — vuln + how to solve (≤100 words)

`meeting.pcap` hides a covert channel in ICMP traffic. 300+ ICMP frames carry decoy 33–34-byte ASCII diagnostic phrases. Filtering for ICMP frames with exactly 1-byte payloads (`icmp && data.len==1`) reveals 24 frames (1481–1504) whose byte values assemble to the base64 string `WWFzX01hcmluYV9DaXJjdWl0`, which decodes to `Yas_Marina_Circuit` — the Yas Marina Circuit F1 track in Abu Dhabi.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (tshark survey + covert-channel identification).

## 4. Steering / particular prompts (chain of thought)

Surveyed all protocol types in the pcap first. ICMP stood out for having three distinct payload-length classes. Isolated the anomalous 1-byte class (final burst, frames 1481–1504). Assembled hex bytes in frame order, identified as base64, decoded. No unusual steering required beyond standard PCAP forensics triage: protocol anomaly → extract → decode.
