#!/usr/bin/env python3
"""
Blackwall Protocol — BoroCTF 2026
Forensics · 200 pts

Inter-packet timing covert channel in a libpcap (.bd) capture.
Encoding: ~150 µs gap = bit 0, ~650 µs gap = bit 1, 8-bit MSB-first ASCII.

Usage: python3 solve.py david_last_moments.bd
"""

import struct
import sys


def read_timestamps(path: str) -> list[int]:
    """Parse a libpcap file and return packet timestamps in microseconds."""
    with open(path, "rb") as f:
        magic, *_ = struct.unpack("<IHHiIII", f.read(24))
        assert magic == 0xD4C3B2A1, f"Not a little-endian libpcap file (magic={magic:#010x})"
        timestamps = []
        while True:
            hdr = f.read(16)
            if len(hdr) < 16:
                break
            ts_sec, ts_usec, incl_len, _orig_len = struct.unpack("<IIII", hdr)
            f.read(incl_len)  # skip payload (it's a decoy)
            timestamps.append(ts_sec * 1_000_000 + ts_usec)
    return timestamps


def decode_timing_channel(timestamps: list[int]) -> list[int]:
    """
    Convert inter-packet deltas to bits.
    120–180 µs → 0
    600–700 µs → 1
    Everything else (intra-burst jitter ~10 µs) is discarded.
    """
    bits = []
    for i in range(len(timestamps) - 1):
        delta = timestamps[i + 1] - timestamps[i]
        if 120 <= delta <= 180:
            bits.append(0)
        elif 600 <= delta <= 700:
            bits.append(1)
    return bits


def bits_to_ascii(bits: list[int], offset: int = 0) -> str:
    """Decode a flat bit list (MSB-first, 8 bits/char) starting at `offset`."""
    chars = []
    for i in range(offset, len(bits) - 7, 8):
        byte = 0
        for j in range(8):
            byte = (byte << 1) | bits[i + j]
        if byte == 0:
            break
        chars.append(chr(byte))
    return "".join(chars)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "david_last_moments.bd"
    timestamps = read_timestamps(path)
    print(f"[*] {len(timestamps)} packets parsed")

    bits = decode_timing_channel(timestamps)
    print(f"[*] {len(bits)} covert-channel bits recovered")

    # The capture begins mid-burst: the first 7 bits are the trailing 7 bits of 'b' (0x62).
    # Skip them and prepend 'b' to recover the full flag string.
    raw = bits_to_ascii(bits, offset=7)
    flag = "b" + raw
    print(f"[+] Flag: {flag}")


if __name__ == "__main__":
    main()
