# Meeting Location · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Yas_Marina_Circuit}`

## Challenge

> I've got the network traffic from a well-known athlete. We don't know who the athlete is yet,
> but we'll address that after we confirm where they are meeting the other party. You know he
> will pay big bucks if we can get pictures of this athlete and why they are there for him.
> They're definitely talking in code about a secret meeting place in these packets. Take a look
> when you have a second. If you can figure out where they are heading, there's 200 boroPoints
> in it for you. This could be the end of all our suffering if we figure this out.

Handout: `meeting.pcap` (165.9 KB). No remote service.

## Recon

Opening the pcap in Wireshark (or surveying with `tshark`) reveals a deliberately noisy capture
designed to bury a covert channel under decoy traffic:

| Protocol | Approx. frames | Notes |
|---|---|---|
| TCP (HTTP) | large | Single-packet conversations to `generichost.net` |
| SMTP/IMF | present | Generic mail content |
| FTP (anonymous) | present | Unremarkable transfers |
| DNS | present | Queries to popular public domains |
| NTP | 5 | 48-byte high-entropy payloads — no recoverable structure |
| **ICMP** | **324** | Three distinct payload-length classes |

The ICMP traffic is the key. `tshark` filtered on ICMP shows three payload sizes:

- **33–34 bytes** (majority, 300 frames): ASCII diagnostic phrases —
  "automated health check diagnostic", "network diagnostic ping sweep tool", etc. These are
  decoy noise masquerading as legitimate pings.
- **1 byte** (24 frames, frame numbers 1481–1504): the final burst — this is the covert channel.

## Vulnerability / key insight

**ICMP covert channels** hide data in the payload (or type/code/sequence) fields of ICMP Echo
Request/Reply packets. Standard diagnostic tools (`ping`) use a fixed, predictable payload; any
deviation — especially a tiny uniform payload at the end of a session — is a signal. The general
technique is:

1. Filter for the anomalous ICMP traffic (abnormal payload length, late timing, restricted
   source/destination pair).
2. Extract the payload bytes in frame order.
3. Identify the encoding (here: each single byte is one character of a base64 string; assembled
   they form a complete base64 token).
4. Decode.

This is an entry-level PCAP forensics pattern: **use protocol field anomalies as the selector,
not content keywords** (the flag never appears in plaintext in the capture).

## Exploitation

### Step 1 — isolate the single-byte ICMP frames

```bash
tshark -r meeting.pcap -Y "icmp && data.len==1" \
       -T fields -e frame.number -e data.data
```

Output (frames 1481–1504):

```
1481    57
1482    57
1483    46
1484    7a
1485    58
1486    30
1487    31
1488    68
1489    63
1490    6d
1491    6c
1492    75
1493    59
1494    56
1495    39
1496    44
1497    61
1498    58
1499    4a
1500    6a
1501    64
1502    57
1503    6c
1504    30
```

### Step 2 — assemble the bytes and decode

```python
import base64

# hex payload bytes in frame order
raw_hex = "57 57 46 7a 58 30 31 68 63 6d 6c 75 59 56 39 44 61 58 4a 6a 64 57 6c 30"
b64_str = bytes.fromhex(raw_hex.replace(" ", "")).decode()
# b64_str = "WWFzX01hcmluYV9DaXJjdWl0"

print(base64.b64decode(b64_str).decode())
# Yas_Marina_Circuit
```

The decoded value is `Yas_Marina_Circuit` — the **Yas Marina Circuit** in Abu Dhabi, the venue
for the Formula 1 Abu Dhabi Grand Prix. Wrapping in the flag format gives the answer.

### One-liner reproduction

```bash
python3 -c '
import base64, subprocess, re
out = subprocess.check_output(
    ["tshark", "-r", "meeting.pcap", "-Y", "icmp && data.len==1",
     "-T", "fields", "-e", "data.data"],
    text=True
)
b64 = "".join(chr(int(h, 16)) for h in out.split())
print("boroCTF{" + base64.b64decode(b64).decode() + "}")
'
```

## Flag & lesson

```
boroCTF{Yas_Marina_Circuit}
```

**Lesson:** when a pcap contains ICMP traffic, always check whether the payload length or content
deviates from a fixed pattern. Decoy "diagnostic ping" noise at uniform large sizes is a classic
red herring; a short burst of anomalously small (or structured) payloads at the end of a session
is almost always the channel. Filter on the anomaly first, assemble bytes in frame order, then
check for common encodings (base64, hex, ASCII) before reaching for anything exotic.
