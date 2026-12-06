"""Verified constructions and checks for the supplied xxh3_ref.py.

Run `python3 strategy_analysis.py` for deterministic self-checks.
The collision constructor requires the FULL seed; this is not a seed solver.
"""

from collections import Counter
import random
import struct

import xxh3_ref as ref

B = 1 << 32
C = B - 1
INITIAL = [
    ref.XXH_PRIME32_3, ref.XXH_PRIME64_1, ref.XXH_PRIME64_2,
    ref.XXH_PRIME64_3, ref.XXH_PRIME64_4, ref.XXH_PRIME32_2,
    ref.XXH_PRIME64_5, ref.XXH_PRIME32_1,
]


def word(buf, offset):
    return struct.unpack_from("<Q", buf, offset)[0]


def inverse_avalanche(value):
    value ^= value >> 32
    value = value * pow(0x165667919E3779F9, -1, 1 << 64) & ref.MASK64
    return value ^ (value >> 37)


def accumulator(message, seed):
    secret = ref.get_secret(seed)
    acc = INITIAL.copy()
    for n in range((len(message) - 1) // 64):
        ref.accumulate_512(acc, message[n * 64:n * 64 + 64],
                           secret[n * 8:n * 8 + 64])
    ref.accumulate_512(acc, message[-64:], secret[121:185])
    return acc


def message_for_accumulator(seed, target):
    """Realize any eight specified 64-bit accumulator words in 256 bytes."""
    secret = ref.get_secret(seed)
    message = bytearray(256)
    base = INITIAL.copy()
    ref.accumulate_512(base, message[128:192], secret[16:80])
    ref.accumulate_512(base, message[192:256], secret[121:185])
    for lane in range(8):
        first_high = word(secret, 8 * lane) >> 32
        second_low = word(secret, 8 * (lane + 1)) & C
        needed = (target[lane ^ 1] - base[lane ^ 1]) & ref.MASK64
        first_low = ((needed & C) - second_low) & C
        carry = (first_low + second_low) >> 32
        second_high = ((needed >> 32) - first_high - carry) & C
        struct.pack_into("<Q", message, 8 * lane,
                         (first_high << 32) | first_low)
        struct.pack_into("<Q", message, 64 + 8 * lane,
                         (second_high << 32) | second_low)
    return bytes(message)


def canonical_collision_message(seed):
    """Return M(seed) with the seed-independent digest CANONICAL_DIGEST."""
    secret = ref.get_secret(seed)
    target = []
    for pair in range(4):
        target.extend([word(secret, 11 + 16 * pair),
                       word(secret, 117 + 16 * pair + 8)])
    return message_for_accumulator(seed, target)


CANONICAL_DIGEST = struct.pack(
    ">QQ", ref.avalanche((~(256 * ref.XXH_PRIME64_2)) & ref.MASK64),
    ref.avalanche((256 * ref.XXH_PRIME64_1) & ref.MASK64),
)


def complement_pair(d):
    first = bytearray(576)
    second = bytearray(576)
    for offset in (7 * 64, 6 * 64 + 8):
        struct.pack_into("<Q", first, offset, d)
        struct.pack_into("<Q", second, offset, d ^ ref.MASK64)
    return bytes(first), bytes(second)


def weak_union_count(bits=32):
    """Exact finite-state count of the generalized complement manifolds.

    State bit index 2*a_previous + carry encodes a possible addition state.
    Interior bits require b_i = 1-a_i; the most significant b bit is free.
    This is an exact count over all (lo(T), hi(T)), not a simulation.
    """
    if bits < 2:
        raise ValueError("bits must be >= 2")
    states = [(a, carry) for a in range(2) for carry in range(2)]

    def transition(mask, lo_bit, hi_bit):
        result = 0
        for index, (previous, carry) in enumerate(states):
            if not (mask >> index) & 1:
                continue
            for a in range(2):
                total = (a ^ lo_bit) + ((1 - a) ^ hi_bit) + carry
                if total % 2 == previous:
                    result |= 1 << (2 * a + total // 2)
        return result

    def accepts(mask, lo_bit, hi_bit):
        for index, (previous, carry) in enumerate(states):
            if not (mask >> index) & 1:
                continue
            for a in range(2):
                for b in range(2):
                    total = (a ^ lo_bit) + (b ^ hi_bit) + carry
                    if total % 2 == previous and total // 2 == a:
                        return True
        return False

    counts = Counter({0: 2, 9: 1, 6: 1})
    for _ in range(bits - 2):
        following = Counter()
        for mask, count in counts.items():
            for lo_bit in range(2):
                for hi_bit in range(2):
                    following[transition(mask, lo_bit, hi_bit)] += count
        counts = following
    return sum(count * accepts(mask, lo_bit, hi_bit)
               for mask, count in counts.items()
               for lo_bit in range(2) for hi_bit in range(2))


def self_check():
    rng = random.Random(20261023)
    seeds = [0, 1, C, B, (1 << 63) - 1, 1 << 63, ref.MASK64]
    seeds += [rng.getrandbits(64) for _ in range(100)]
    for seed in seeds:
        value = rng.getrandbits(64)
        assert inverse_avalanche(ref.avalanche(value)) == value
        target = [rng.getrandbits(64) for _ in range(8)]
        assert accumulator(message_for_accumulator(seed, target), seed) == target
        first = canonical_collision_message(seed)
        next_seed = (seed + 1) & ref.MASK64
        second = canonical_collision_message(next_seed)
        assert first != second
        assert ref.xxh3_128(first, seed) == CANONICAL_DIGEST
        assert ref.xxh3_128(second, next_seed) == CANONICAL_DIGEST
    print(f"Arbitrary accumulators and cross-seed collisions: {len(seeds)} seeds passed")
    print("Canonical digest:", CANONICAL_DIGEST.hex())

    k7 = word(ref.kSecret, 56)
    exceptional_t = ((B - 1) << 32) | (B // 2)
    exceptional_seed = (k7 - exceptional_t) & ref.MASK64
    first, second = complement_pair(B // 2 - 1)
    assert (((exceptional_t & C) ^ (B // 2 - 1)) +
            (exceptional_t >> 32)) & C == B - 2
    assert ref.xxh3_128(first, exceptional_seed) != ref.xxh3_128(second, exceptional_seed)
    print(f"Original manifold counterexample confirmed: seed={exceptional_seed:#018x}")

    for _ in range(100):
        a = rng.randrange(B)
        b = (C - a) ^ (rng.randrange(2) << 31)
        x = rng.randrange(max(0, 2 * a - C), min(C, 2 * a) + 1)
        y = 2 * a - x
        t = ((b ^ y) << 32) | (a ^ x)
        seed = (k7 - t) & ref.MASK64
        first, second = complement_pair(a | (b << 32))
        assert accumulator(first, seed) == accumulator(second, seed)
        assert ref.xxh3_128(first, seed) == ref.xxh3_128(second, seed)
    print("Generalized complement manifolds: 100 examples passed")

    for bits in range(2,9):
        size = 1 << bits
        union = set()
        for a in range(size):
            for b in (size - 1 - a, (size - 1 - a) ^ (size // 2)):
                for x in range(max(0, 2 * a - size + 1), min(size - 1, 2 * a) + 1):
                    union.add((a ^ x, b ^ (2 * a - x)))
        assert len(union) == weak_union_count(bits)
    for bits in range(3, 33):
        assert weak_union_count(bits) == 14 * 3 ** (bits - 3)
    count = weak_union_count()
    print(f"Generalized union: {count} seeds; density={count / 2**64:.12g}")


if __name__ == "__main__":
    self_check()
