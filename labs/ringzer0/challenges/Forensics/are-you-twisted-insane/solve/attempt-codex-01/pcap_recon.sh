#!/usr/bin/env bash
set -euo pipefail

cd /work/solve/attempt-codex-01/work
pcap=extracted/B51BAB1F23694A95D6E5665737688F08.pcap

echo "[nonce] ${NONCE:-none}"
echo "[tools]"
for t in tshark capinfos tcpdump rtpdump sox ffmpeg python3; do
  command -v "$t" && "$t" --version 2>&1 | head -2 || true
done

echo "[capinfos]"
capinfos "$pcap" || true

echo "[protocol hierarchy]"
tshark -r "$pcap" -q -z io,phs || true

echo "[conversations udp]"
tshark -r "$pcap" -q -z conv,udp || true

echo "[sip summary]"
tshark -r "$pcap" -Y sip -T fields \
  -e frame.number -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport \
  -e sip.Method -e sip.Status-Code -e sip.Call-ID -e sip.CSeq.method \
  | head -200 || true

echo "[rtp fields sample]"
tshark -r "$pcap" -d udp.port==8000,rtp -d udp.port==8002,rtp -Y rtp -T fields \
  -e frame.number -e ip.src -e udp.srcport -e ip.dst -e udp.dstport \
  -e rtp.ssrc -e rtp.seq -e rtp.p_type -e rtp.marker -e rtp.timestamp \
  | head -200 || true

echo "[rtp streams]"
tshark -r "$pcap" -q -z rtp,streams || true
