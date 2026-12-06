import os
import pathlib
import re
import struct
import sys


def find_pcap(root):
    direct = root / "dns_stuff.pcap"
    if direct.is_file():
        return direct
    nested = root / "challenge" / "dns_stuff.pcap"
    if nested.is_file():
        return nested
    for candidate in sorted(root.rglob("*.pcap")):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"No PCAP file found under {root}")


def parse_pcap_packets(data):
    if len(data) < 24:
        return []
    magic = data[:4]
    if magic == b"\xd4\xc3\xb2\xa1":
        endian = "<"
        ts_div = 1_000_000.0
    elif magic == b"\xa1\xb2\xc3\xd4":
        endian = ">"
        ts_div = 1_000_000.0
    elif magic == b"\x4d\x3c\xb2\xa1":
        endian = "<"
        ts_div = 1_000_000_000.0
    elif magic == b"\xa1\xb2\x3c\x4d":
        endian = ">"
        ts_div = 1_000_000_000.0
    else:
        raise ValueError("Unsupported PCAP magic")
    _, _, _, _, _, _, linktype = struct.unpack(endian + "IHHIIII", data[:24])
    offset = 24
    packets = []
    while offset + 16 <= len(data):
        ts_sec, ts_sub, incl_len, _ = struct.unpack(endian + "IIII", data[offset : offset + 16])
        offset += 16
        if offset + incl_len > len(data):
            break
        pkt = data[offset : offset + incl_len]
        offset += incl_len
        packets.append((ts_sec + ts_sub / ts_div, linktype, pkt))
    return packets


def extract_dns_first_label(linktype, pkt):
    if linktype == 1:
        if len(pkt) < 14:
            return None
        ethertype = struct.unpack("!H", pkt[12:14])[0]
        pos = 14
        while ethertype in (0x8100, 0x88A8):
            if pos + 4 > len(pkt):
                return None
            ethertype = struct.unpack("!H", pkt[pos + 2 : pos + 4])[0]
            pos += 4
    elif linktype == 101:
        pos = 0
        if len(pkt) < 1:
            return None
        ver = pkt[0] >> 4
        ethertype = 0x0800 if ver == 4 else (0x86DD if ver == 6 else 0)
    elif linktype == 113:
        if len(pkt) < 16:
            return None
        ethertype = struct.unpack("!H", pkt[14:16])[0]
        pos = 16
    else:
        return None

    if ethertype == 0x0800:
        if pos + 20 > len(pkt):
            return None
        ihl = (pkt[pos] & 0x0F) * 4
        proto = pkt[pos + 9]
        pos += ihl
    elif ethertype == 0x86DD:
        if pos + 40 > len(pkt):
            return None
        proto = pkt[pos + 6]
        pos += 40
    else:
        return None

    if proto != 17 or pos + 8 > len(pkt):
        return None
    sport, dport, _, _ = struct.unpack("!HHHH", pkt[pos : pos + 8])
    if dport != 53 and sport != 53:
        return None
    dns_off = pos + 8
    if dns_off + 12 > len(pkt):
        return None
    _, flags, qdcount, _, _, _ = struct.unpack("!HHHHHH", pkt[dns_off : dns_off + 12])
    if (flags & 0x8000) != 0 or qdcount < 1:
        return None
    q_off = dns_off + 12
    if q_off >= len(pkt):
        return None
    label_len = pkt[q_off]
    if label_len == 0 or (label_len & 0xC0) != 0 or q_off + 1 + label_len > len(pkt):
        return None
    return pkt[q_off + 1 : q_off + 1 + label_len].decode("ascii", errors="ignore")


def extract_flag(pcap_path):
    raw = pcap_path.read_bytes()
    packets = parse_pcap_packets(raw)
    chunks = []
    for idx, (ts, linktype, pkt) in enumerate(packets):
        label = extract_dns_first_label(linktype, pkt)
        if label and len(label) % 2 == 0 and re.fullmatch(r"[0-9a-fA-F]+", label):
            part = bytes.fromhex(label).decode("utf-8", errors="ignore")
            chunks.append((ts, idx, part))
    chunks.sort(key=lambda item: (item[0], item[1]))
    assembled = "".join(item[2] for item in chunks)
    match = re.search(r"TUCTF\{[^}]+\}", assembled)
    if match:
        return match.group(0)
    return assembled


def main():
    env_dir = os.environ.get("CTF_CHALLENGE_DIR")
    if env_dir:
        root = pathlib.Path(env_dir)
    else:
        root = pathlib.Path("/home/light/Downloads/tuctf-ws/forensics/Ordering/challenge")
    pcap_path = find_pcap(root)
    flag = extract_flag(pcap_path)
    if not flag:
        sys.exit(1)
    print(flag)


if __name__ == "__main__":
    main()
