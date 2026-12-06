#!/usr/bin/env python3
import re
import socket
import struct
import sys
import zipfile
import zlib
from collections import defaultdict
from pathlib import Path

ZIP = Path("../../handout/a26a10853f9d170feba6ab9b627ad156.zip")
TARGET_PATH = b"GET /askldj3lkj234.php "


def pcapng_packets(blob):
    endian = "<"
    off = 0
    while off + 12 <= len(blob):
        btype, blen = struct.unpack_from(endian + "II", blob, off)
        if blen < 12 or off + blen > len(blob):
            break
        body = blob[off + 8 : off + blen - 4]
        if btype == 0x0A0D0D0A:
            endian = "<" if body[:4] == b"\x4d\x3c\x2b\x1a" else ">"
        elif btype == 6 and len(body) >= 20:
            caplen = struct.unpack_from(endian + "I", body, 12)[0]
            yield body[20 : 20 + caplen]
        off += blen


def ip4(raw):
    return socket.inet_ntoa(raw)


def tcp_payloads(pcap_blob):
    for pkt in pcapng_packets(pcap_blob):
        if len(pkt) < 14 or struct.unpack("!H", pkt[12:14])[0] != 0x0800:
            continue
        ip = pkt[14:]
        if len(ip) < 20 or ip[0] >> 4 != 4 or ip[9] != 6:
            continue
        ihl = (ip[0] & 0x0F) * 4
        total = struct.unpack("!H", ip[2:4])[0]
        tcp = ip[ihl:total]
        if len(tcp) < 20:
            continue
        sport, dport, seq, _ack, off_flags = struct.unpack("!HHIIH", tcp[:14])
        doff = (off_flags >> 12) * 4
        payload = tcp[doff:]
        if payload:
            src, dst = ip4(ip[12:16]), ip4(ip[16:20])
            yield (src, sport, dst, dport, seq, payload)


def flow_bytes(pcap_blob):
    flows = defaultdict(dict)
    for src, sport, dst, dport, seq, payload in tcp_payloads(pcap_blob):
        direction = (src, sport, dst, dport)
        flows[direction][seq] = payload
    for direction, chunks in flows.items():
        yield direction, b"".join(chunks[k] for k in sorted(chunks))


def main():
    with zipfile.ZipFile(ZIP) as zf:
        names = zf.namelist()
        if len(names) != 1:
            raise SystemExit(f"unexpected archive contents: {names}")
        pcap = zf.read(names[0])

    target_client = None
    for direction, data in flow_bytes(pcap):
        if TARGET_PATH in data:
            src, sport, dst, dport = direction
            target_client = (src, sport, dst, dport)
            break
    if target_client is None:
        raise SystemExit("target request not found")

    src, sport, dst, dport = target_client
    server_flow = (dst, dport, src, sport)
    response = None
    for direction, data in flow_bytes(pcap):
        if direction == server_flow and b"HTTP/1.1 200 OK" in data:
            response = data
            break
    if response is None:
        raise SystemExit("target response not found")

    header_end = response.find(b"\r\n\r\n")
    body = response[header_end + 4 :]
    text = zlib.decompress(body).decode("ascii")
    match = re.search(r"FLAG-[A-Za-z0-9]+", text)
    if not match:
        raise SystemExit(f"flag not found in decoded response: {text!r}")
    print(match.group(0))


if __name__ == "__main__":
    main()
