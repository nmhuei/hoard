#!/usr/bin/env python3
import ast
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def unshift_right_xor(y, shift):
    x = 0
    for i in range(31, -1, -1):
        bit = (y >> i) & 1
        if i + shift <= 31:
            bit ^= (x >> (i + shift)) & 1
        x |= bit << i
    return x


def unshift_left_xor_mask(y, shift, mask):
    x = 0
    for i in range(32):
        bit = (y >> i) & 1
        if i - shift >= 0 and ((mask >> i) & 1):
            bit ^= (x >> (i - shift)) & 1
        x |= bit << i
    return x


def untemper(y):
    y = unshift_right_xor(y, 18)
    y = unshift_left_xor_mask(y, 15, 0xEFC60000)
    y = unshift_left_xor_mask(y, 7, 0x9D2C5680)
    y = unshift_right_xor(y, 11)
    return y & 0xffffffff


def temper(y):
    y &= 0xffffffff
    y ^= y >> 11
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= y >> 18
    return y & 0xffffffff


def twist(state):
    n, m = 624, 397
    mag = [0, 0x9908B0DF]
    out = [0] * n
    for i in range(n):
        y = (state[i] & 0x80000000) | (state[(i + 1) % n] & 0x7fffffff)
        out[i] = state[(i + m) % n] ^ (y >> 1) ^ mag[y & 1]
    return [x & 0xffffffff for x in out]


def test_sequence(name, seq):
    vals = [x & 0xffffffff for x in seq]
    if len(vals) < 700:
        return
    state = [untemper(x) for x in vals[:624]]
    nxt_state = twist(state)
    preds = [temper(x) for x in nxt_state]
    matches = sum(1 for a, b in zip(preds, vals[624:624 + len(preds)]) if a == b)
    lowbit_or_matches = sum(1 for a, b in zip(preds, vals[624:624 + len(preds)]) if (a | 1) == b)
    print(name, "matches", matches, "or1_matches", lowbit_or_matches, "first_pred", preds[:5], "first_actual", vals[624:629])


def main():
    pairs = ast.literal_eval(DATA.read_text())
    facts = []
    for c, n in pairs:
        fs = []
        base.factor(n, fs)
        fs.sort()
        facts.append((c, n, fs[0], fs[1]))
    test_sequence("c_low32", [c for c, _, _, _ in facts])
    test_sequence("n_low32", [n for _, n, _, _ in facts])
    test_sequence("p_sorted", [p for _, _, p, _ in facts])
    test_sequence("q_sorted", [q for _, _, _, q in facts])
    interleaved = []
    for _, _, p, q in facts:
        interleaved.extend([p, q])
    test_sequence("p_q_interleaved_sorted", interleaved)
    interleaved2 = []
    for _, _, p, q in facts:
        interleaved2.extend([q, p])
    test_sequence("q_p_interleaved_sorted", interleaved2)


if __name__ == "__main__":
    raise SystemExit(main())
