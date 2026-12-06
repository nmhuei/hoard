# Silent Sentinel — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Vanguard_1}`

## 1. Solve script

Manual shell commands — see `solve/README.md`. No standalone Python script; the carve uses `tshark` + `xxd`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`space.pcap` carries 108 UDP decoy telemetry packets (port 5005) and one anomalous ~84 KB TCP transfer (port 8080). HTTP export mis-parses it, so we carve the raw client-payload hex with `tshark -T fields -e tcp.payload`, pipe through `xxd -r -p`, and recover a complete JPEG. The image is a Smithsonian NASM photo of **Vanguard 1** — confirmed by EXIF metadata (`Satellite, Vanguard 1, Backup.`, accession A19761019000). Flag: `boroCTF{Vanguard_1}`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min (one attempt).

## 4. Steering / particular prompts

Identified two traffic layers immediately (UDP telemetry = noise, TCP port 8080 = target). Tried HTTP export first; on failure switched to raw hex carve via `tshark`. EXIF metadata read after recovering the JPEG — no manual reverse-image search needed; the accession record named the satellite directly.
