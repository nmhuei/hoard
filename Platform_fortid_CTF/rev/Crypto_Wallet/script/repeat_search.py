#!/usr/bin/env python3
"""Test the 262,144 12-word valid BIP39 phrases with first 11 repeated."""
import hashlib
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "solver"))
from solve import WORDS, TARGET, priv_from_mnemonic, eth_address, recover


def worker(job):
    index, word = job
    prefix = 0
    for _ in range(11):
        prefix = (prefix << 11) | index
    for suffix in range(128):
        entropy = ((prefix << 7) | suffix).to_bytes(16, "big")
        final_idx = (suffix << 4) | (hashlib.sha256(entropy).digest()[0] >> 4)
        mnemonic = " ".join([word] * 11 + [WORDS[final_idx]])
        private = priv_from_mnemonic(mnemonic)
        if eth_address(private) == TARGET:
            return mnemonic
    return None


if __name__ == "__main__":
    start = time.monotonic()
    jobs = list(enumerate(WORDS))
    workers = min(int(os.environ.get("WORKERS", "8")), mp.cpu_count())
    with mp.Pool(processes=workers) as pool:
        for count, hit in enumerate(pool.imap_unordered(worker, jobs, chunksize=8), 1):
            if count % 128 == 0:
                print(f"Checked {count * 128:,} candidates in {time.monotonic()-start:.1f}s", flush=True)
            if hit is not None:
                print(f"MATCH: {hit}", flush=True)
                recover(hit, verbose=True)
                pool.terminate()
                break
        else:
            print(f"No match after {2048*128:,} checks ({time.monotonic()-start:.1f}s).", flush=True)
