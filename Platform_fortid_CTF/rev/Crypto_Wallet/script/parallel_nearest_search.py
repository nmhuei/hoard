#!/usr/bin/env python3
"""Parallel short-list search for four candidate location-based BIP39 triples.

Searches the first --top N closest words to each airport, optionally permuting
the four triplets. Intended as a *heuristic*, not exhaustive of all 900m cells.

    python3 script/parallel_nearest_search.py --top 20 --permute --workers 8
    python3 script/parallel_nearest_search.py --top 50 --workers 8
"""
import argparse
import hashlib
import itertools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"solver"))
from solve import WORD_INDEX,TARGET,eth_address,priv_from_mnemonic,recover

NAMES=("ord","lax","msp","jfk")
POOLS=[]

def make_pool(top):
    global POOLS
    POOLS=[]
    for n in NAMES:
        lines=(HERE/f"{n}_nearest_{top}.txt").read_text().splitlines()
        POOLS.append([tuple(WORD_INDEX[w] for w in s.split(".")) for s in lines if s.strip()])

def init(pools):
    global POOLS
    POOLS=pools

def worker(task):
    order, first=task
    groups=[POOLS[i] for i in order]
    for p1,p2,p3 in itertools.product(groups[1],groups[2],groups[3]):
        indexes=first+p1+p2+p3
        full=0
        for n in indexes:
            full=full<<11|n
        ent=(full>>4).to_bytes(16,"big")
        if (hashlib.sha256(ent).digest()[0]>>4) != (full&15):
            continue
        # Word lists are BIP39, so the complete phrase is valid.
        mnemonic=" ".join(WORDS_LOCAL[i] for i in indexes)
        p=priv_from_mnemonic(mnemonic)
        if eth_address(p)==TARGET:
            return mnemonic
    return None

WORDS_LOCAL=()
def init_with_words(pools,words):
    global POOLS,WORDS_LOCAL
    POOLS=pools
    WORDS_LOCAL=words


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--top",type=int,default=20)
    parser.add_argument("--permute",action="store_true")
    parser.add_argument("--workers",type=int,default=min(os.cpu_count() or 2,8))
    args=parser.parse_args()
    from solve import WORDS
    make_pool(args.top)
    orders=list(itertools.permutations(range(4))) if args.permute else [(0,1,2,3)]
    jobs=[(order,first) for order in orders for first in POOLS[order[0]]]
    count=0
    start=time.monotonic()
    print(f"Starting {len(jobs)} jobs for {len(orders)} orderings, top {args.top}, workers {args.workers}",flush=True)
    with mp.Pool(processes=args.workers,initializer=init_with_words,initargs=(POOLS,WORDS)) as pool:
        for found in pool.imap_unordered(worker,jobs,chunksize=1):
            count+=1
            if count%max(1,len(jobs)//20)==0:
                print(f"Progress {count}/{len(jobs)} jobs, elapsed {time.monotonic()-start:.1f}s",flush=True)
            if found:
                print(f"FOUND: {found}",flush=True)
                recover(found,True)
                pool.terminate()
                return
    theoretical=sum(len(POOLS[order[0]])*len(POOLS[order[1]])*len(POOLS[order[2]])*len(POOLS[order[3]]) for order in orders)
    print(f"No matching wallet after {theoretical:,} mnemonic combinations ({time.monotonic()-start:.1f}s).",flush=True)

if __name__=="__main__":
    main()
