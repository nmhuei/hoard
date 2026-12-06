#!/usr/bin/env bash
# Phantom — BoroCTF 2026 · Misc 200
# Extracts the covert exfil channel from TCP Timestamp TSval bytes (21 ACK packets)
# and XORs each low byte with 0x2a to recover the flag.
#
# Usage: bash solve.sh <path-to-phantom.pcap>

PCAP="${1:-phantom.pcap}"

tshark -r "$PCAP" \
  -Y "tcp.flags==0x0010 && ip.dst==198.51.100.22" \
  -T fields -e tcp.options.timestamp.tsval \
| python3 -c "
import sys
vals = [int(x) for x in sys.stdin if x.strip()]
print(bytes((v & 0xff) ^ 0x2a for v in vals).decode())
"
# Output: boroCTF{M1nd_th3_G4P}
