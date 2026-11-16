#!/usr/bin/env python3
"""Check a hand-built semantic rule: airports' IATA initials for what3words.

ORD=O/R/D, MSP=M/S/P, JFK=J/F/K; for LAX use L/A/word ending X
or L/A/word containing X (because no L/A/X triple occurs within 900m).
Try every matching triple with all 24 group orders. No writeups.
"""
import argparse
import hashlib
import itertools
import multiprocessing as mp
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"solver"))
from solve import TARGET,WORD_INDEX,priv_from_mnemonic,eth_address,apk_checksum,recover
HERE=ROOT/"script"

POOLS=[]
def init(p):global POOLS;POOLS=p

def job(item):
    ordering,g0=item
    other=[POOLS[i] for i in ordering[1:]]
    tested=passed=0
    for g1,g2,g3 in itertools.product(*other):
        words=g0+g1+g2+g3
        tested+=1
        if not apk_checksum(words):continue
        passed+=1
        phrase=" ".join(words)
        private=priv_from_mnemonic(phrase)
        if eth_address(private)==TARGET:
            return tested,passed,phrase
    return tested,passed,None

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--lax",choices=("x_end","ex_prefix","x_any","initial_la"),default="x_any")
    p.add_argument("--fixed-order",action="store_true")
    p.add_argument("--workers",type=int,default=8)
    p.add_argument("--only-strict-bip39",action="store_true")
    args=p.parse_args()
    from solve import valid_mnemonic
    paths=[f"wordplay_ord.txt",f"wordplay_{args.lax}.txt",f"wordplay_msp.txt",f"wordplay_jfk.txt"]
    pools=[]
    for f in paths:
        lines=(HERE/f).read_text().splitlines()
        selected=[tuple(s.strip().split(".")) for s in lines if s.strip()]
        if args.only_strict_bip39:
            selected=[tuple(t) for t in selected if all(w in WORD_INDEX for w in t)]
        pools.append(selected)
    perms=[tuple(range(4))] if args.fixed_order else list(itertools.permutations(range(4)))
    jobs=[(order,first) for order in perms for first in pools[order[0]]]
    estimated=len(perms)
    for pool in pools:estimated*=len(pool)
    print("LAX interpretation:",args.lax,"BIP39-only triplets:",args.only_strict_bip39)
    print("Pool sizes:",[len(p) for p in pools],"permutations:",len(perms),"candidates:",estimated,flush=True)
    start=time.monotonic()
    tested=passed=0
    with mp.Pool(args.workers,initializer=init,initargs=(pools,)) as pool:
        for i,result in enumerate(pool.imap_unordered(job,jobs,chunksize=1),1):
            t,v,phrase=result
            tested+=t
            passed+=v
            if phrase:
                print("TARGET WALLET FOUND",phrase,flush=True)
                recover(phrase,verbose=True)
                pool.terminate()
                return
            if i and i%max(1,len(jobs)//5)==0:
                print("jobs",i,"/",len(jobs),"tested",tested,"checksum passing",passed,"elapsed",round(time.monotonic()-start,1),flush=True)
    print("No target. Tested",tested,"checksum passing",passed,"seconds",round(time.monotonic()-start,1),flush=True)

if __name__=="__main__":main()
