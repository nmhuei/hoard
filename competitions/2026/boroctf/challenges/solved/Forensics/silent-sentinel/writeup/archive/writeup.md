# Silent Sentinel · Forensics · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Vanguard_1}`

## Challenge

We intercepted a packet capture containing a mix of modern station telemetry and an anomalous TCP file transfer. Analysts believe the rogue uplink successfully recovered an image of an iconic historical spacecraft where the crime must have taken place originally.

> Flag format: `boroCTF{satellite_name_with_underscores}`

Handout: `space.pcap` (95.7 KB). Remote: None (offline).

## Recon

Opening `space.pcap` in Wireshark reveals two layers of traffic:

1. **108 UDP packets on port 5005** — each carries JSON blobs with `ALT`/`PWR` sensor readings. This is decoy telemetry noise; nothing useful is hidden here.
2. **One TCP conversation: `192.168.51.99:49340 → 192.168.51.50:8080`** — about 84 KB of payload, a non-standard port, and the bulk of the capture size. This is the anomalous "rogue uplink" the challenge refers to.

Wireshark's HTTP export-objects (`File → Export Objects → HTTP`) mis-parses the transfer (the HTTP framing is absent or malformed), so a raw payload carve is required.

## Vulnerability / key insight

The key insight is **TCP stream payload extraction**: when a protocol parser fails, go directly to the raw bytes. `tshark` can filter by stream index and data direction, then output raw hex payloads that can be reassembled into the original file. The second key is **EXIF / provenance metadata**: recovered images often carry creator/accession metadata that pinpoints exactly what the object is, without needing prior knowledge.

General technique: `pcap → identify anomalous TCP stream → carve client-side payload bytes → reconstruct file from hex → inspect EXIF`.

## Exploitation

### Step 1 — Carve the TCP stream payload

Filter stream 0, client-to-server direction only (source IP = sender), extract raw hex payloads, strip newlines, then reverse-hex back to binary:

```bash
tshark -r space.pcap \
  -Y 'tcp.stream==0 && ip.src==192.168.51.99 && tcp.len>0' \
  -T fields -e tcp.payload \
  | tr -d '\n' \
  | xxd -r -p \
  > stream.bin
```

### Step 2 — Confirm the file type

```bash
file stream.bin
# stream.bin: JPEG image data, JFIF standard 1.01, ...
```

The binary starts with `FF D8` (JPEG SOI) and ends with `FF D9` (EOI) — a complete 800×653 JPEG. Rename to `recovered.jpg`.

### Step 3 — Identify the satellite

Open `recovered.jpg`. The image shows a small metallic sphere bristling with six long antenna whips — instantly recognisable as a 1950s-era satellite.

Reading the EXIF metadata confirms it:

```
EXIF:ImageDescription  Satellite, Vanguard 1, Backup.
EXIF:Copyright         Smithsonian NASM 2004-50624-50
EXIF:CatalogNumber     A19761019000
```

This is **Vanguard 1**, launched 17 March 1958 — the fourth artificial Earth satellite, and the oldest still in orbit.

### Step 4 — Construct the flag

Flag format: `boroCTF{satellite_name_with_underscores}`.

Vanguard 1 → spaces become underscores, capitalisation follows the common name: `Vanguard_1`.

```
boroCTF{Vanguard_1}
```

## Flag & lesson

```
boroCTF{Vanguard_1}
```

**Why it worked:** The challenge planted a large file transfer inside a pcap alongside obvious decoy traffic. When the high-level protocol parser (HTTP export) failed, the raw TCP stream carve via `tshark` recovered the complete JPEG. The EXIF metadata then did the heavy lifting for identification — no satellite encyclopaedia needed.

**Lesson for forensics pcaps:** always check UDP decoys vs. anomalous TCP bulk transfers; if the protocol parser fails, carve raw hex from the stream with `tshark -T fields -e tcp.payload`. EXIF/provenance metadata in recovered images is a first-class clue — read it before doing visual reverse-image search.
