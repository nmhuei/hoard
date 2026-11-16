"""Standalone reference and bounded-search baseline; NOT a full-domain solution.
Only the Python standard library is needed. See ISOMORPHISM_SYNTHESIS.md.
"""
from __future__ import annotations
import struct

kSecret = bytes([
    0xb8, 0xfe, 0x6c, 0x39, 0x23, 0xa4, 0x4b, 0xbe, 0x7c, 0x01, 0x81, 0x2c, 0xf7, 0x21, 0xad, 0x1c,
    0xde, 0xd4, 0x6d, 0xe9, 0x83, 0x90, 0x97, 0xdb, 0x72, 0x40, 0xa4, 0xa4, 0xb7, 0xb3, 0x67, 0x1f,
    0xcb, 0x79, 0xe6, 0x4e, 0xcc, 0xc0, 0xe5, 0x78, 0x82, 0x5a, 0xd0, 0x7d, 0xcc, 0xff, 0x72, 0x21,
    0xb8, 0x08, 0x46, 0x74, 0xf7, 0x43, 0x24, 0x8e, 0xe0, 0x35, 0x90, 0xe6, 0x81, 0x3a, 0x26, 0x4c,
    0x3c, 0x28, 0x52, 0xbb, 0x91, 0xc3, 0x00, 0xcb, 0x88, 0xd0, 0x65, 0x8b, 0x1b, 0x53, 0x2e, 0xa3,
    0x71, 0x64, 0x48, 0x97, 0xa2, 0x0d, 0xf9, 0x4e, 0x38, 0x19, 0xef, 0x46, 0xa9, 0xde, 0xac, 0xd8,
    0xa8, 0xfa, 0x76, 0x3f, 0xe3, 0x9c, 0x34, 0x3f, 0xf9, 0xdc, 0xbb, 0xc7, 0xc7, 0x0b, 0x4f, 0x1d,
    0x8a, 0x51, 0xe0, 0x4b, 0xcd, 0xb4, 0x59, 0x31, 0xc8, 0x9f, 0x7e, 0xc9, 0xd9, 0x78, 0x73, 0x64,
    0xea, 0xc5, 0xac, 0x83, 0x34, 0xd3, 0xeb, 0xc3, 0xc5, 0x81, 0xa0, 0xff, 0xfa, 0x13, 0x63, 0xeb,
    0x17, 0x0d, 0xdd, 0x51, 0xb7, 0xf0, 0xda, 0x49, 0xd3, 0x16, 0x55, 0x26, 0x29, 0xd4, 0x68, 0x9e,
    0x2b, 0x16, 0xbe, 0x58, 0x7d, 0x47, 0xa1, 0xfc, 0x8f, 0xf8, 0xb8, 0xd1, 0x7a, 0xd0, 0x31, 0xce,
    0x45, 0xcb, 0x3a, 0x8f, 0x95, 0x16, 0x04, 0x28, 0xaf, 0xd7, 0xfb, 0xca, 0xbb, 0x4b, 0x40, 0x7e,
])

XXH_PRIME32_1 = 0x9E3779B1
XXH_PRIME32_2 = 0x85EBCA77
XXH_PRIME32_3 = 0xC2B2AE3D
XXH_PRIME64_1 = 0x9E3779B185EBCA87
XXH_PRIME64_2 = 0xC2B2AE3D27D4EB4F
XXH_PRIME64_3 = 0x165667B19E3779F9
XXH_PRIME64_4 = 0x85EBCA77C2B2AE63
XXH_PRIME64_5 = 0x27D4EB2F165667C5

MASK64 = 0xFFFFFFFFFFFFFFFF
MASK32 = 0xFFFFFFFF

def get_secret(seed: int) -> bytearray:
    if seed == 0:
        return bytearray(kSecret)
    sec = bytearray(192)
    for i in range(12):
        k_lo = struct.unpack("<Q", kSecret[16*i:16*i+8])[0]
        k_hi = struct.unpack("<Q", kSecret[16*i+8:16*i+16])[0]
        s_lo = (k_lo + seed) & MASK64
        s_hi = (k_hi - seed) & MASK64
        sec[16*i:16*i+8] = struct.pack("<Q", s_lo)
        sec[16*i+8:16*i+16] = struct.pack("<Q", s_hi)
    return sec

def avalanche(h: int) -> int:
    h ^= (h >> 37)
    h = (h * 0x165667919E3779F9) & MASK64
    h ^= (h >> 32)
    return h

def mul128_fold64(lhs: int, rhs: int) -> int:
    prod = lhs * rhs
    lo = prod & MASK64
    hi = (prod >> 64) & MASK64
    return lo ^ hi

def mix2accs(acc0: int, acc1: int, sec0: int, sec1: int) -> int:
    return mul128_fold64(acc0 ^ sec0, acc1 ^ sec1)

def merge_accs(acc: list[int], secret_bytes: bytes | bytearray, start: int) -> int:
    res = start & MASK64
    for i in range(4):
        sec0 = struct.unpack("<Q", secret_bytes[16*i:16*i+8])[0]
        sec1 = struct.unpack("<Q", secret_bytes[16*i+8:16*i+16])[0]
        res = (res + mix2accs(acc[2*i], acc[2*i+1], sec0, sec1)) & MASK64
    return avalanche(res)

def accumulate_512(acc: list[int], in_bytes: bytes | bytearray, sec_bytes: bytes | bytearray) -> None:
    for lane in range(8):
        data_val = struct.unpack("<Q", in_bytes[lane*8:lane*8+8])[0]
        sec_val = struct.unpack("<Q", sec_bytes[lane*8:lane*8+8])[0]
        data_key = data_val ^ sec_val
        acc[lane ^ 1] = (acc[lane ^ 1] + data_val) & MASK64
        lo32 = data_key & MASK32
        hi32 = (data_key >> 32) & MASK32
        acc[lane] = (acc[lane] + lo32 * hi32) & MASK64

def xxh3_128(msg: bytes | bytearray, seed: int) -> bytes:
    length = len(msg)
    assert 256 <= length <= 1024
    secret = get_secret(seed)
    acc = [
        XXH_PRIME32_3, XXH_PRIME64_1, XXH_PRIME64_2, XXH_PRIME64_3,
        XXH_PRIME64_4, XXH_PRIME32_2, XXH_PRIME64_5, XXH_PRIME32_1
    ]
    nbStripes = (length - 1) // 64
    for n in range(nbStripes):
        in_stripe = msg[n*64:(n+1)*64]
        sec_stripe = secret[n*8:n*8+64]
        accumulate_512(acc, in_stripe, sec_stripe)
    
    in_last = msg[length - 64:length]
    sec_last = secret[192 - 64 - 7 : 192 - 7]
    accumulate_512(acc, in_last, sec_last)

    sec_low = secret[11:11+64]
    low64 = merge_accs(acc, sec_low, length * XXH_PRIME64_1)

    sec_high = secret[192 - 64 - 11 : 192 - 11]
    high64 = merge_accs(acc, sec_high, ~(length * XXH_PRIME64_2))

    return struct.pack(">QQ", high64, low64)


INITIAL = [XXH_PRIME32_3, XXH_PRIME64_1, XXH_PRIME64_2, XXH_PRIME64_3,
           XXH_PRIME64_4, XXH_PRIME32_2, XXH_PRIME64_5, XXH_PRIME32_1]
CANONICAL = bytes.fromhex('93c2e5c9ca54b468b6eeceb6b66f609a')
MAX_CALLS = 1_000_000


def unavalanche(value: int) -> int:
    value ^= value >> 32
    value = value * 0x08DA8EE41D6DF849 & MASK64
    return value ^ (value >> 37)


def word(data, offset):
    return struct.unpack_from('<Q', data, offset)[0]


def accumulator(message, secret):
    acc = INITIAL.copy()
    for data_offset, key_offset in ((0, 0), (64, 8), (128, 16), (192, 121)):
        accumulate_512(acc, message[data_offset:data_offset + 64], secret[key_offset:key_offset + 64])
    return acc


def synthesize(coordinate: int) -> bytes:
    """Exact 256-byte canonical preimage, requiring the FULL coordinate."""
    secret = get_secret(coordinate & MASK64)
    keys = [[word(secret, offset + 8 * lane) for lane in range(8)] for offset in (0, 8, 16)]
    target = [word(secret, (11 if lane % 2 == 0 else 117) + 8 * lane) for lane in range(8)]
    message = bytearray(256)
    coefficients = []
    for lane in range(8):
        high = 1 - (((keys[0][lane] >> 32) + (keys[1][lane] >> 32)) & 1)
        coefficients.append(((keys[0][lane] >> 32) ^ high) + (keys[1][lane] >> 32))
        for stripe in range(3):
            struct.pack_into('<Q', message, 64 * stripe + 8 * lane,
                             (keys[stripe][lane] & MASK32) | ((high if stripe == 0 else 0) << 32))
    baseline = accumulator(message, secret)
    q = [0] * 8

    def cross(lane):
        return sum(((keys[t][lane] & MASK32) ^ q[lane]) - (keys[t][lane] & MASK32) for t in (0, 1))

    for bit in range(32):
        for lane in range(8):
            residual = target[lane] - baseline[lane] - coefficients[lane] * q[lane] - cross(lane ^ 1)
            if (residual >> bit) & 1:
                q[lane] |= 1 << bit
    for lane in range(8):
        for stripe in (0, 1):
            offset = 64 * stripe + 8 * lane
            struct.pack_into('<Q', message, offset, word(message, offset) ^ q[lane])
    actual = accumulator(message, secret)
    assert all((a - t) & MASK32 == 0 for a, t in zip(actual, target))
    for lane in range(8):
        offset = 128 + 8 * lane
        correction = (target[lane ^ 1] - actual[lane ^ 1]) & MASK64
        struct.pack_into('<Q', message, offset, (word(message, offset) + correction) & MASK64)
    assert accumulator(message, secret) == target
    assert xxh3_128(message, coordinate & MASK64) == CANONICAL
    return bytes(message)


class SequentialPlant:
    """Host harness. Solvers receive only this object's hash callback."""
    def __init__(self, coordinate):
        self._coordinate = coordinate & MASK64
        self.transcript = []

    def hash(self, message):
        if not 256 <= len(message) <= 1024:
            raise ValueError('invalid message length')
        if len(self.transcript) >= MAX_CALLS:
            raise RuntimeError('call budget exhausted')
        message = bytes(message)
        digest = xxh3_128(message, (self._coordinate + len(self.transcript)) & MASK64)
        self.transcript.append((message, digest))
        return digest


def bounded_search(oracle, start: int, count: int):
    """Search an explicitly supplied cyclic interval, with no hidden-C access.

    Returns a verified collision or None. Guaranteed only when the true C is
    reached with enough fuel and two host calls remaining to submit its pair.
    Time is linear in count; this does not solve full-domain recovery.
    """
    if not 0 <= start <= MASK64 or not 1 <= count <= 1 << 64:
        raise ValueError('invalid search interval')
    probe = bytes(256)
    response = oracle(probe)
    calls = 1
    for offset in range(count):
        candidate = (start + offset) & MASK64
        if xxh3_128(probe, candidate) != response:
            continue
        if calls + 2 > MAX_CALLS:
            return None
        first = synthesize((candidate + calls) & MASK64)
        second = synthesize((candidate + calls + 1) & MASK64)
        a, b = oracle(first), oracle(second)
        calls += 2
        if first != second and a == b:
            return dict(indices=[calls - 2, calls - 1], messages_hex=[first.hex(), second.hex()],
                        digest=a.hex(), candidate=candidate, candidates_evaluated=offset + 1, calls=calls)
    return None


def known_coordinate_control(oracle, coordinate):
    """Positive control only: its coordinate argument is extra information."""
    first, second = synthesize(coordinate), synthesize((coordinate + 1) & MASK64)
    a, b = oracle(first), oracle(second)
    if first == second or a != b:
        raise RuntimeError('positive control failed')
    return dict(indices=[0, 1], messages_hex=[first.hex(), second.hex()], digest=a.hex(), calls=2)


def main():
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    control = commands.add_parser('control', help='known-coordinate positive control; not hidden recovery')
    control.add_argument('--coordinate', type=lambda x: int(x, 0), required=True)
    search = commands.add_parser('search-demo', help='hidden host coordinate; explicitly bounded guest search')
    search.add_argument('--host-coordinate', type=lambda x: int(x, 0), required=True)
    search.add_argument('--start', type=lambda x: int(x, 0), required=True)
    search.add_argument('--count', type=lambda x: int(x, 0), required=True)
    args = parser.parse_args()
    if args.command == 'control':
        plant = SequentialPlant(args.coordinate)
        result = known_coordinate_control(plant.hash, args.coordinate)
        scope = 'known-coordinate control; C supplied to constructor'
    else:
        plant = SequentialPlant(args.host_coordinate)
        result = bounded_search(plant.hash, args.start, args.count)
        scope = 'bounded interval only; no full-domain or fuel guarantee'
    print(json.dumps(dict(scope=scope, result=result), indent=2))
    return 0 if result is not None else 2


if __name__ == '__main__':
    raise SystemExit(main())
