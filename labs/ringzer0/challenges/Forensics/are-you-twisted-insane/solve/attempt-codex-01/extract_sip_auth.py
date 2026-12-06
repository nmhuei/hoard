#!/usr/bin/env python3
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_pcap


def main():
    pcap = Path("solve/attempt-codex-01/work/extracted/B51BAB1F23694A95D6E5665737688F08.pcap")
    payloads = []
    for no, ts, pkt in parse_pcap.read_packets(pcap):
        l3 = parse_pcap.parse_l3(pkt)
        if not l3:
            continue
        proto, src, dst, l4 = l3
        if proto != 6:
            continue
        t = parse_pcap.parse_tcp(l4)
        if not t:
            continue
        sp, dp, flags, payload = t
        if payload:
            text = payload.decode("latin1", "ignore")
            if "sip:" in text.lower() or "SIP/2.0" in text:
                payloads.append((no, src, sp, dst, dp, text))

    full = "\n".join(x[-1] for x in payloads)
    for header in ["Authorization", "Proxy-Authorization", "WWW-Authenticate"]:
        print(f"[{header}]")
        for m in re.finditer(rf"^{header}:\s*(.*(?:\n[ \t].*)*)", full, re.M):
            print(m.group(1).replace("\r", "").strip())

    print("[all digest params]")
    for m in re.finditer(r'(?:Authorization|Proxy-Authorization|WWW-Authenticate):\s*Digest\s+([^\r\n]+)', full):
        params = {}
        for k, qv, bare in re.findall(r'(\w+)=("([^"]*)"|[^, \r\n]+)', m.group(1)):
            params[k] = bare if bare != "" else qv.strip('"')
        print(params)


if __name__ == "__main__":
    main()
