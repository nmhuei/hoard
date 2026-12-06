#!/usr/bin/env python3
"""
Step 1 of the solve: pull the static cipher constants straight out of main.wasm.

The Go/ebiten binary stores everything the flag derivation needs as constants in
the WebAssembly linear-memory data segments, reached through Go slice headers
({ptr uint64; len uint64; cap uint64}). This script parses the data section into
a flat memory image, dereferences each slice header, and writes the raw bytes to
`constants.txt` so the writeup's referenced values are reproducible artifacts and
not magic numbers.

    python3 extract_constants.py [path/to/main.wasm] > constants.txt
"""
import struct
import sys
import os

# Slice-header addresses (each holds a 24-byte {ptr,len,cap}).
ADDRS = {
    "targets (magic X coords, []uint64)": 7395440,
    "seed_key ([]byte)":                  7395472,
    "ciphertext ([]byte)":                7395504,
    "sbox_A ([]byte)":                     7395568,
    "sbox_B ([]byte)":                     7395600,
}


def read_uleb(b, p):
    res = shift = 0
    while True:
        byte = b[p]; p += 1
        res |= (byte & 0x7f) << shift
        if not (byte & 0x80):
            return res, p
        shift += 7


def load_wasm_memory(path):
    data = open(path, "rb").read()
    assert data[:4] == b"\x00asm", "not a wasm module"
    pos = 8
    segs = []
    while pos < len(data):
        sec_id = data[pos]; pos += 1
        sec_len, pos = read_uleb(data, pos)
        sec_end = pos + sec_len
        if sec_id == 11:  # Data section
            p = pos
            count, p = read_uleb(data, p)
            for _ in range(count):
                flags, p = read_uleb(data, p)
                if flags == 0:
                    assert data[p] == 0x41; p += 1
                    off, p = read_uleb(data, p)
                    assert data[p] == 0x0b; p += 1
                    size, p = read_uleb(data, p)
                    segs.append((off, data[p:p+size])); p += size
                elif flags == 1:
                    size, p = read_uleb(data, p); p += size
                elif flags == 2:
                    _, p = read_uleb(data, p)
                    assert data[p] == 0x41; p += 1
                    off, p = read_uleb(data, p)
                    assert data[p] == 0x0b; p += 1
                    size, p = read_uleb(data, p)
                    segs.append((off, data[p:p+size])); p += size
        pos = sec_end
    hi = max(o + len(b) for o, b in segs)
    mem = bytearray(hi)
    for o, b in segs:
        mem[o:o+len(b)] = b
    return mem


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else \
        os.path.join(os.path.dirname(__file__), "..", "handout", "main.wasm")
    mem = load_wasm_memory(path)

    def hdr(addr):
        return (struct.unpack_from("<Q", mem, addr)[0],
                struct.unpack_from("<Q", mem, addr + 8)[0])

    print("# Gopher's Adventure! — static cipher constants extracted from main.wasm")
    print(f"# source: {os.path.abspath(path)}\n")

    for label, addr in ADDRS.items():
        ptr, ln = hdr(addr)
        # For a []uint64 slice the header `len` counts elements, so the byte
        # span is len*8; for []byte it is len.
        elem_size = 8 if "uint64" in label else 1
        raw = bytes(mem[ptr:ptr + ln * elem_size])
        print(f"## {label}")
        print(f"slice_header_addr = {addr}")
        print(f"data_ptr          = {hex(ptr)}  len = {ln}")
        if "uint64" in label:
            vals = struct.unpack_from(f"<{ln}Q", raw)
            print("values            = " + ", ".join(hex(v) for v in vals))
        print("hex               = " + raw.hex())
        if "sbox" in label:
            print("is_permutation    = " + str(sorted(raw) == list(range(256))))
        print()


if __name__ == "__main__":
    main()
