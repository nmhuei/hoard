#!/usr/bin/env python3
"""Combine location-derived candidate what3words triples and match wallet address.

Supply four text files, one 3-word address per line, each file corresponding
to a location. Lines may be '///one.two.three' or 'one two three'.
Only BIP39-compatible English triple candidates will be retained.

Usage:
 python3 script/triplet_search.py --self-test
 python3 script/triplet_search.py script/ord.txt script/lax.txt script/msp.txt script/jfk.txt
 python3 script/triplet_search.py --permute script/ord.txt script/lax.txt script/msp.txt script/jfk.txt
"""
import argparse
import hashlib
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "solver"))
from solve import WORDS, WORD_INDEX, TARGET, recover, priv_from_mnemonic, eth_address


def read_pool(path):
    pool = []
    invalid = 0
    for row in Path(path).read_text().splitlines():
        row = row.strip().lower().removeprefix("///")
        if not row or row.startswith("#"):
            continue
        words = tuple(row.replace(".", " ").split())
        if len(words) != 3 or any(w not in WORD_INDEX for w in words):
            invalid += 1
            continue
        if words not in pool:
            pool.append(words)
    print(f"{path}: {len(pool)} compatible triples, ignored {invalid}", flush=True)
    return pool


def checksum_ok(words):
    assert len(words) == 12
    bits = 0
    for word in words:
        bits = (bits << 11) | WORD_INDEX[word]
    ent = (bits >> 4).to_bytes(16, "big")
    return (hashlib.sha256(ent).digest()[0] >> 4) == (bits & 15)


def scan(pools, target, permute=False):
    seen = set()
    valid = checked = 0
    orders = itertools.permutations(range(4)) if permute else [(0, 1, 2, 3)]
    for order in orders:
        for p0, p1, p2 in itertools.product(*(pools[k] for k in order[:3])):
            head = p0 + p1 + p2
            head_bits = 0
            for w in head:
                head_bits = (head_bits << 11) | WORD_INDEX[w]
            for p3 in pools[order[3]]:
                checked += 1
                # The first 9 words give 99 bits, the next two give 22 bits,
                # and the high 7 bits of the final word finish BIP39 entropy.
                a, b, c = (WORD_INDEX[w] for w in p3)
                entropy = (((((head_bits << 11) | a) << 11) | b) << 7) | (c >> 4)
                if (hashlib.sha256(entropy.to_bytes(16, "big")).digest()[0] >> 4) != (c & 15):
                    continue
                valid += 1
                mnemonic = " ".join(head + p3)
                if mnemonic in seen:
                    continue
                seen.add(mnemonic)
                if eth_address(priv_from_mnemonic(mnemonic)) == target:
                    print("Found address match for:", mnemonic, flush=True)
                    if target == TARGET:
                        recover(mnemonic, verbose=True)
                    return mnemonic
    print(f"Exhausted {checked:,} combinations; {valid:,} passed BIP39 checksum; 0 matches.", flush=True)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", help="Four files with location candidate triples")
    ap.add_argument("--permute", action="store_true", help="Try all 24 assignments of airport groups")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        mnemonic = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
        words = mnemonic.split()
        pool = [tuple(words[i:i+3]) for i in range(0, 12, 3)]
        target = eth_address(priv_from_mnemonic(mnemonic))
        print(f"Synthetic known wallet target: 0x{target}")
        assert checksum_ok(words)
        assert scan([[p] for p in pool], target) == mnemonic
        print("Self-test passed: BIP39 and Ethereum derivation identical to known vector.")
    else:
        if len(args.files) != 4:
            ap.error("Four pool files required (one per target airport)")
        pools = [read_pool(f) for f in args.files]
        if any(not x for x in pools):
            ap.error("No BIP39-compatible candidates in at least one pool.")
        scan(pools, TARGET, args.permute)


if __name__ == "__main__":
    main()
