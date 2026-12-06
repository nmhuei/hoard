#!/usr/bin/env python3
import collections
import ipaddress
import struct
import sys
from pathlib import Path


def ip(x):
    return str(ipaddress.ip_address(x))


def read_packets(path):
    data = Path(path).read_bytes()
    if data[:4] == b"\xd4\xc3\xb2\xa1":
        endian = "<"
    elif data[:4] == b"\xa1\xb2\xc3\xd4":
        endian = ">"
    else:
        raise SystemExit("not a classic pcap")
    off = 24
    idx = 0
    while off + 16 <= len(data):
        ts_sec, ts_usec, incl_len, orig_len = struct.unpack_from(endian + "IIII", data, off)
        off += 16
        pkt = data[off : off + incl_len]
        off += incl_len
        idx += 1
        yield idx, ts_sec + ts_usec / 1_000_000, pkt


def parse_l3(pkt):
    if len(pkt) < 14:
        return None
    eth_type = struct.unpack("!H", pkt[12:14])[0]
    if eth_type != 0x0800:
        return None
    ipoff = 14
    if len(pkt) < ipoff + 20:
        return None
    vihl = pkt[ipoff]
    ihl = (vihl & 0x0F) * 4
    proto = pkt[ipoff + 9]
    src = ip(pkt[ipoff + 12 : ipoff + 16])
    dst = ip(pkt[ipoff + 16 : ipoff + 20])
    total = struct.unpack("!H", pkt[ipoff + 2 : ipoff + 4])[0]
    l4 = pkt[ipoff + ihl : ipoff + total]
    return proto, src, dst, l4


def parse_udp(l4):
    if len(l4) < 8:
        return None
    sp, dp, ln, csum = struct.unpack("!HHHH", l4[:8])
    return sp, dp, l4[8:ln]


def parse_tcp(l4):
    if len(l4) < 20:
        return None
    sp, dp = struct.unpack("!HH", l4[:4])
    off = (l4[12] >> 4) * 4
    flags = l4[13]
    return sp, dp, flags, l4[off:]


def rtp_info(payload):
    if len(payload) < 12:
        return None
    b0, b1, seq, ts, ssrc = struct.unpack("!BBHII", payload[:12])
    version = b0 >> 6
    if version != 2:
        return None
    cc = b0 & 0x0F
    x = (b0 >> 4) & 1
    m = b1 >> 7
    pt = b1 & 0x7F
    hlen = 12 + 4 * cc
    if len(payload) < hlen:
        return None
    if x:
        if len(payload) < hlen + 4:
            return None
        ext_len = struct.unpack("!H", payload[hlen + 2 : hlen + 4])[0] * 4
        hlen += 4 + ext_len
    return pt, seq, ts, ssrc, m, payload[hlen:]


def main():
    pcap = sys.argv[1]
    tcp_payloads = []
    udp_counts = collections.Counter()
    rtp = collections.defaultdict(list)
    udp_samples = collections.defaultdict(bytes)
    for no, ts, pkt in read_packets(pcap):
        l3 = parse_l3(pkt)
        if not l3:
            continue
        proto, src, dst, l4 = l3
        if proto == 6:
            t = parse_tcp(l4)
            if not t:
                continue
            sp, dp, flags, payload = t
            if payload:
                tcp_payloads.append((no, ts, src, sp, dst, dp, payload))
        elif proto == 17:
            u = parse_udp(l4)
            if not u:
                continue
            sp, dp, payload = u
            key = (src, sp, dst, dp)
            udp_counts[key] += 1
            if len(udp_samples[key]) < 64:
                udp_samples[key] += payload[: 64 - len(udp_samples[key])]
            ri = rtp_info(payload)
            if ri:
                pt, seq, rts, ssrc, m, body = ri
                rtp[(src, sp, dst, dp, ssrc, pt)].append((no, ts, seq, rts, m, body))

    print("[sip/http-ish tcp payloads]")
    for no, ts, src, sp, dst, dp, payload in tcp_payloads:
        text = payload[:500].decode("latin1", "replace")
        if any(x in text for x in ("SIP/2.0", "INVITE", "ACK ", "BYE ", "REGISTER", "HTTP/")):
            print(f"--- frame={no} {src}:{sp}->{dst}:{dp} len={len(payload)}")
            print(text.replace("\r", ""))

    print("[udp conversations]")
    for k, c in udp_counts.most_common():
        sample = udp_samples[k].hex()
        print(f"{k[0]}:{k[1]} -> {k[2]}:{k[3]} packets={c} sample={sample[:80]}")

    print("[rtp streams]")
    outdir = Path("rtp_payloads")
    outdir.mkdir(exist_ok=True)
    for idx, (key, vals) in enumerate(sorted(rtp.items(), key=lambda kv: -len(kv[1])), 1):
        src, sp, dst, dp, ssrc, pt = key
        vals.sort(key=lambda x: x[2])
        seqs = [v[2] for v in vals]
        raw = b"".join(v[5] for v in vals)
        path = outdir / f"stream{idx}_pt{pt}_{src}_{sp}_to_{dst}_{dp}_ssrc{ssrc:x}.raw"
        path.write_bytes(raw)
        print(
            f"{idx}: {src}:{sp}->{dst}:{dp} ssrc={ssrc:x} pt={pt} "
            f"packets={len(vals)} seq={seqs[0]}..{seqs[-1]} bytes={len(raw)} file={path}"
        )


if __name__ == "__main__":
    main()
