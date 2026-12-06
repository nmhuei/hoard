# Blackwall Protocol · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{s4nd3v1st4n_gh0st_1n_th3_m4ch1n3_8f92a}`

## Challenge

A "braindance (BD) datastream" was intercepted just before the target crossed the Blackwall. The raw
feed is described as heavily corrupted, but the challenge hint says there is "something in the
machine." No remote; offline only.

Handout: `blackwall_protocol_v2.zip` (4.3 MB) containing two files:

- `bd_tuner.py` — a cosmetic Python script that plays a Cyberpunk-2077-themed animation
- `david_last_moments.bd` — a libpcap capture file (magic `d4c3b2a1`, little-endian)

## Recon

**bd_tuner.py** is almost entirely theatre — `rich` console output, `time.sleep` calls — but lines
30–34 contain the crucial clue:

```python
for i in range(1, 6):
    delay = random.choice([0.15, 0.65])   # Matches our timing channel delays!
    ...
    time.sleep(delay)
```

The comment is explicit: 0.15 s and 0.65 s are the two timing symbols of a **network timing covert
channel**.

**david_last_moments.bd** is a standard libpcap file. Parsing the global header confirms the
snapshot-length format. The capture contains 14 741 UDP packets between `192.168.77.1` and
`192.168.77.2`. Every payload is a fixed `ARASAKA_NEURAL_LINK_FRAME` string — a decoy. The real
signal is not in the payload bytes at all.

Computing inter-packet deltas $\Delta t_i = t_{i+1} - t_i$ (in microseconds) reveals a trimodal
histogram:

| Bucket | Count | Meaning |
|--------|-------|---------|
| $\approx 10\ \mu\text{s}$ | ~14 170 | intra-burst gaps (jitter, discarded) |
| $\approx 150\ \mu\text{s}$ | ~178 | covert symbol **0** |
| $\approx 650\ \mu\text{s}$ | ~197 | covert symbol **1** |

The 375 "significant" gaps ($120{-}180\ \mu\text{s}$ or $600{-}700\ \mu\text{s}$) carry the data.

## Vulnerability / Key Insight

This is a classic **inter-packet timing covert channel** (a steganographic technique documented in
network-covert-channel literature since the 1990s). The channel encodes binary data purely in the
_time between packets_, not in payload contents. Two delay values encode the two binary symbols:

$$\Delta t \approx 150\ \mu\text{s} \Rightarrow \text{bit} = 0$$
$$\Delta t \approx 650\ \mu\text{s} \Rightarrow \text{bit} = 1$$

The general detection strategy:

1. Strip the payload — if all payloads are identical or trivially patterned, the data is elsewhere.
2. Compute $\Delta t$ between consecutive packets.
3. Plot a histogram — a timing channel produces distinct clusters well separated from ordinary
   network jitter.
4. Threshold between clusters to recover a bit string, then decode as ASCII (or whatever encoding
   the channel uses).

The encoding here is **8-bit MSB-first ASCII** with a small alignment correction: the first 7 bits
of the recovered string are the trailing 7 bits of `'b'` (0x62), so the opening `b` of `boroCTF`
is split across the burst boundary. Dropping the first 7 bits and prepending `'b'` corrects the
stream.

## Exploitation

### Step 1 — Parse the pcap manually

The `.bd` extension is cosmetic; the file is a standard libpcap v2.4. Parse without any external
library:

```python
import struct

def read_pcap(path):
    with open(path, "rb") as f:
        # 24-byte global header
        magic, ver_maj, ver_min, thiszone, sigfigs, snaplen, network = \
            struct.unpack("<IHHiIII", f.read(24))
        assert magic == 0xd4c3b2a1, "not a pcap (LE)"
        packets = []
        while True:
            hdr = f.read(16)
            if len(hdr) < 16:
                break
            ts_sec, ts_usec, incl_len, orig_len = struct.unpack("<IIII", hdr)
            payload = f.read(incl_len)
            ts_us = ts_sec * 1_000_000 + ts_usec
            packets.append(ts_us)
    return packets
```

### Step 2 — Extract inter-packet deltas and threshold

```python
timestamps = read_pcap("david_last_moments.bd")
deltas = [timestamps[i+1] - timestamps[i] for i in range(len(timestamps)-1)]

bits = []
for d in deltas:
    if 120 <= d <= 180:      # ~150 µs → 0
        bits.append(0)
    elif 600 <= d <= 700:    # ~650 µs → 1
        bits.append(1)
    # else: intra-burst jitter, discard
```

### Step 3 — Decode ASCII, fix the alignment

```python
def bits_to_ascii(bits):
    chars = []
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for j in range(8):
            byte = (byte << 1) | bits[i + j]
        chars.append(chr(byte))
    return "".join(chars)

# First 7 bits are the tail of 'b' (0x62 = 0b01100010); offset 7 gives clean chars
raw = bits_to_ascii(bits[7:])
flag = "b" + raw          # prepend the dropped leading char
print(flag)
# boroCTF{s4nd3v1st4n_gh0st_1n_th3_m4ch1n3_8f92a}
```

### Why the alignment offset?

The capture begins mid-packet-burst. The very first covert-channel gap occurs after the opening
burst, and only the last 7 bits of `'b'` (0x62 = `0b_0110_0010`) are captured in those first 7
gap-bits. Since `b` starts with a `0` MSB, and the stream is MSB-first, slicing at `bits[7:]`
gives clean 8-bit character boundaries from the second character onward.

## Flag & Lesson

```
boroCTF{s4nd3v1st4n_gh0st_1n_th3_m4ch1n3_8f92a}
```

**Why it worked:** the payload was a pure decoy; all information was in the timing between packets.
The `bd_tuner.py` hint was the key unlock — its own `random.choice([0.15, 0.65])` delays name the
exact thresholds.

**General lesson:** when a pcap's payloads are suspiciously uniform or "corrupted," always compute
$\Delta t$ and histogram the inter-packet gaps. Two-valued timing channels are easy to spot and
decode. The hint/tuner script is always worth reading carefully even if it looks like cosmetic
flavour text.
