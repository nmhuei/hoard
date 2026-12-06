# Phantom · Misc · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{M1nd_th3_G4P}`

## Challenge

> We managed to tap the line between Apex Renewable Energy's DMZ and their internal database segment.
> Find out what is really governing Apex Energy's internal routing and recover the exfiltrated flag.
> Do you get the gist of this challenge?

Offline challenge. Handout: `Phantom.zip` (~9.7 MB) containing `phantom.pcap` (34 MB, 500 021 packets, Raw IPv4) and `network_map.html` (Apex Energy topology diagram — DB server at 10.0.50.100).

## Recon

Open the PCAP in Wireshark (or `tshark -r phantom.pcap -q -z io,stat,0`):

- **500 000 SYN packets** — src = 192.168.x.y (variable octets), dst = 10.0.50.100 (the DB), dst port varied, every packet carrying the 12-byte ASCII payload `junk_traffic`. All share identical ip.id=1, ttl=64, win=8192, seq=0. These are pure decoy/noise — a simulated SYN flood.
- **21 ACK packets** at the tail — src = 10.0.50.100, dst = 198.51.100.22:443 (external exfil host), flags=0x0010, len=0. These ACKs look benign at a glance (zero payload), but each one has a **different checksum** — a cue that some non-payload field is varying.

Inspecting the TCP Options field of those 21 ACKs reveals the key: each carries a **TCP Timestamp option** (`kind=8, len=10`) of the form:

```
08 0a 00 00 00 XX 00 00 00 00 00 00
```

The TSval low byte `XX` differs on every packet. The TSecr is always zero. There is one byte of signal per ACK packet — 21 bytes total.

## Vulnerability / key insight

**TCP Timestamp option as a covert exfiltration channel.** The TCP Timestamp option (RFC 7323) is legitimate, common, and rarely inspected by IDS/firewall rules. The TSval field is nominally a monotonically-increasing clock value, but the sender controls it. By encoding one byte of payload in the low byte of TSval per ACK packet, an attacker can exfiltrate arbitrary data while the packet's actual TCP payload is zero — the traffic looks like ordinary keep-alive or session-maintenance ACKs.

The challenge name "Phantom" and the hint "Do you get the gist of this challenge?" ("gist" → gap) both point to: *the real data is hiding in the gap between the massive SYN flood (junk) and the tiny exfil flow*. The SYN flood is a red herring / smokescreen to bury the 21 meaningful packets in 500 000 decoys.

General technique: whenever a PCAP has an overwhelming volume of one traffic type (flood, broadcast storm, etc.) and a tiny count of a different type, the tiny minority often carries the actual signal. Always filter by `tcp.flags`, protocol, and direction to isolate outliers.

The XOR obfuscation ($b_i \oplus 0x2a$) is a trivial layer on top — the key 0x2a (`*`) is a common CTF XOR byte. If the extracted bytes look like garbage but have a printable structure once XORed, try low-value single-byte keys.

## Exploitation

### Step 1 — isolate the exfil ACKs

```bash
tshark -r phantom.pcap \
  -Y "tcp.flags==0x0010 && ip.dst==198.51.100.22" \
  -T fields -e tcp.options.timestamp.tsval
```

Output (21 values):
```
72 69 88 69 105 126 108 81 103 27 68 78 117 94 66 25 117 109 30 122 87
```

As ASCII these read `HEXEi~lQg\x1bDNu^B\x19um\x1ezW` — the leading `HEX` is a misleading artefact; the real encoding is XOR, not hex.

### Step 2 — XOR each byte with 0x2a

$c_i = b_i \oplus 0x2a$

```
72^0x2a=88='X'  ... wait, let's just run it:
```

```bash
tshark -r phantom.pcap \
  -Y "tcp.flags==0x0010 && ip.dst==198.51.100.22" \
  -T fields -e tcp.options.timestamp.tsval \
| python3 -c "
import sys
vals = [int(x) for x in sys.stdin if x.strip()]
print(bytes((v & 0xff) ^ 0x2a for v in vals).decode())
"
```

Output:
```
boroCTF{M1nd_th3_G4P}
```

### Full one-liner solve script

See `solve/attempt-claude-01/findings.md` for the exact command. The curated script is in `writeup/submission/solve/solve.sh`.

## Flag & lesson

```
boroCTF{M1nd_th3_G4P}
```

**Why it worked:** the SYN flood was a red herring at 500 000 packets; the actual exfiltration was 21 zero-payload ACK packets using the TCP Timestamp option's TSval field to carry one byte per packet. Filtering to `tcp.flags==0x0010` and the exfil destination IP immediately isolated the signal from the noise. A trivial single-byte XOR ($\oplus\ 0x2a$) was the final obfuscation layer.

**Lesson:** in covert-channel PCAP challenges, filter ruthlessly by protocol/flag/direction to find the statistical minority. TCP Options fields (Timestamp, NOP padding, custom options) and IP ID/TTL fields are classic covert-channel carriers — always check varying fields in zero-payload packets.
