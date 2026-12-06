#!/usr/bin/env python3
import gzip
import os
import re
import socket
import struct
import zlib
from collections import defaultdict
from urllib.parse import unquote

PCAP = "work/inventory/extract/9c70d92df25f0c124f04eaa190f7aa65.pcap"
OUT = "work/pyhttp"


def blocks(path):
    with open(path, "rb") as f:
        while True:
            hdr = f.read(8)
            if len(hdr) < 8:
                return
            btype, blen = struct.unpack("<II", hdr)
            body = f.read(blen - 12)
            f.read(4)
            yield btype, body


def packets(path):
    endian = "<"
    for btype, body in blocks(path):
        if btype == 0x0A0D0D0A:
            magic = body[:4]
            endian = "<" if magic == b"\x4d\x3c\x2b\x1a" else ">"
        elif btype == 6:
            if len(body) < 20:
                continue
            _ifid, _tsh, _tsl, caplen, _orig = struct.unpack(endian + "IIIII", body[:20])
            yield body[20 : 20 + caplen]


def ip4(addr):
    return socket.inet_ntoa(addr)


def tcp_payloads():
    rows = []
    for pkt in packets(PCAP):
        if len(pkt) < 14:
            continue
        eth_type = struct.unpack("!H", pkt[12:14])[0]
        if eth_type != 0x0800:
            continue
        ip = pkt[14:]
        if len(ip) < 20 or ip[0] >> 4 != 4 or ip[9] != 6:
            continue
        ihl = (ip[0] & 0x0F) * 4
        total = struct.unpack("!H", ip[2:4])[0]
        src, dst = ip4(ip[12:16]), ip4(ip[16:20])
        tcp = ip[ihl:total]
        if len(tcp) < 20:
            continue
        sport, dport, seq, ack, off_flags = struct.unpack("!HHIIH", tcp[:14])
        doff = (off_flags >> 12) * 4
        payload = tcp[doff:]
        if payload:
            rows.append((src, sport, dst, dport, seq, payload))
    return rows


def unchunk(data):
    out = bytearray()
    i = 0
    while True:
        j = data.find(b"\r\n", i)
        if j < 0:
            return data
        line = data[i:j].split(b";", 1)[0].strip()
        try:
            n = int(line, 16)
        except ValueError:
            return data
        i = j + 2
        if n == 0:
            return bytes(out)
        out += data[i : i + n]
        i += n + 2


def decode_body(headers, body):
    h = headers.lower()
    if b"transfer-encoding: chunked" in h:
        body = unchunk(body)
    if b"content-encoding: gzip" in h:
        try:
            body = gzip.decompress(body)
        except Exception:
            pass
    elif b"content-encoding: deflate" in h:
        try:
            body = zlib.decompress(body)
        except Exception:
            pass
    return body


def carve_http(buf, label):
    objs = []
    pos = 0
    while True:
        req = buf.find(b"HTTP/", pos)
        get = min([x for x in [buf.find(b"GET ", pos), buf.find(b"POST ", pos)] if x >= 0] or [-1])
        starts = [x for x in [req, get] if x >= 0]
        if not starts:
            break
        start = min(starts)
        hdr_end = buf.find(b"\r\n\r\n", start)
        if hdr_end < 0:
            break
        headers = buf[start:hdr_end]
        body_start = hdr_end + 4
        m = re.search(br"(?im)^Content-Length:\s*(\d+)", headers)
        body_end = body_start + int(m.group(1)) if m else body_start
        body = buf[body_start:body_end]
        decoded = decode_body(headers, body)
        objs.append((label, headers, decoded))
        pos = max(body_end, body_start)
    return objs


def main():
    os.makedirs(OUT, exist_ok=True)
    flows = defaultdict(dict)
    for src, sport, dst, dport, seq, payload in tcp_payloads():
        key = tuple(sorted([(src, sport), (dst, dport)]))
        direction = f"{src}:{sport}->{dst}:{dport}"
        flows[(key, direction)][seq] = payload

    summary = []
    all_text = []
    for idx, ((key, direction), chunks) in enumerate(sorted(flows.items())):
        data = b"".join(chunks[s] for s in sorted(chunks))
        if not data:
            continue
        stream_file = os.path.join(OUT, f"flow-{idx}.bin")
        open(stream_file, "wb").write(data)
        summary.append(f"flow-{idx} {direction} bytes={len(data)}")
        for n, (label, headers, body) in enumerate(carve_http(data, f"flow-{idx}")):
            safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", headers.splitlines()[0].decode("latin1", "replace"))[:80]
            base = os.path.join(OUT, f"http-{idx}-{n}-{safe}")
            open(base + ".headers.txt", "wb").write(headers + b"\n")
            open(base + ".body", "wb").write(body)
            text = body.decode("latin1", "replace")
            all_text.append((base, headers.decode("latin1", "replace"), text))

    with open(os.path.join(OUT, "summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(summary) + "\n")

    hints = []
    rx = re.compile(r"FLAG-[A-Za-z0-9_{}@./:+?&%#=,';()\\[\\]-]+|flag|chuck|secret|hidden|where|key|pass|ringzer0", re.I)
    for base, headers, text in all_text:
        if rx.search(headers) or rx.search(text):
            hints.append(f"\n== {base} ==\n{headers[:1200]}\n-- body hits --")
            for line in text.splitlines():
                if rx.search(line):
                    hints.append(line[:2000])
    with open(os.path.join(OUT, "hints.txt"), "w", encoding="utf-8", errors="replace") as f:
        f.write("\n".join(hints))

    print(open(os.path.join(OUT, "summary.txt")).read())
    print(open(os.path.join(OUT, "hints.txt"), encoding="utf-8", errors="replace").read())


if __name__ == "__main__":
    main()
