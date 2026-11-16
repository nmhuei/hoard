#!/usr/bin/env python3
"""Validate a feasible 4-word location-hint attack for the Crypto Wallet APK.

Needs a first word from each original 3-word what3words address, keyed by
ORD/LAX/MSP/JFK. Generates BIP39-compatible candidates from offline 900m
pools, checks BIP39 checksum, then derives BIP32 m/44'/60'/0'/0/0.

Usage:
 python3 script/hint_solver.py --self-test
 python3 script/hint_solver.py --first-words soon honey chair snake --address 0x... --fixed-order
 python3 script/hint_solver.py --first-words ord_first lax_first msp_first jfk_first
"""
import argparse
import hashlib
import itertools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"script"
sys.path.insert(0,str(ROOT/"solver"))
from solve import WORDS, WORD_INDEX, TARGET, priv_from_mnemonic, eth_address, recover, valid_mnemonic
POOLS=[]; ADDRESS=TARGET

def init(pools,address):
    global POOLS,ADDRESS
    POOLS=pools; ADDRESS=address

def worker(job):
    order,first=job
    groups=[POOLS[j] for j in order[1:]]
    attempted=valid=0
    for g1,g2,g3 in itertools.product(*groups):
        ind=first+g1+g2+g3
        attempted+=1
        full=0
        for k in ind:full=full<<11|k
        if (hashlib.sha256((full>>4).to_bytes(16,'big')).digest()[0]>>4)!=(full&15):continue
        valid+=1
        phrase=" ".join(WORDS[k] for k in ind)
        if eth_address(priv_from_mnemonic(phrase))==ADDRESS:
            return attempted,valid,phrase
    return attempted,valid,None

def search(first_words,target,permutations,workers=8):
    pools=[]
    for name,word in zip(("ord","lax","msp","jfk"),first_words):
        path=HERE/(name+".txt")
        rows=[tuple(row.strip().split(".")) for row in path.read_text().splitlines()
              if row and not row.startswith("#") and row.startswith(word+".")]
        pools.append([tuple(WORD_INDEX[w] for w in row) for row in rows])
    orders=[(0,1,2,3)] if not permutations else list(itertools.permutations(range(4)))
    jobs=[(order,first) for order in orders for first in pools[order[0]]]
    estimated=len(orders)
    for pool in pools:estimated*=len(pool)
    print("Airport order ORD,LAX,MSP,JFK; word hints:",first_words,flush=True)
    print("Pool sizes:",[len(p) for p in pools],"orders",len(orders),"candidate combinations",estimated,flush=True)
    if any(len(p)==0 for p in pools):return None
    start=time.monotonic()
    checked=valid=0
    with mp.Pool(min(workers,os.cpu_count() or 2), initializer=init,initargs=(pools,target)) as pool:
        for count,(n,m,phrase) in enumerate(pool.imap_unordered(worker,jobs,chunksize=1),1):
            checked+=n;valid+=m
            if phrase:
                print("Wallet matched! Valid phrase:",phrase,flush=True)
                print("Phrases checked:",checked,"BIP39 valid:",valid,"seconds",round(time.monotonic()-start,2),flush=True)
                pool.terminate()
                return phrase
            if count % max(1,len(jobs)//4)==0:
                print("Progress:",count,"/",len(jobs),"checked",checked,"valid",valid,flush=True)
    print("No wallet match after",checked,"candidates, valid BIP39",valid,flush=True)
    return None

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--first-words",nargs=4,help="One known first word of each target 3-word address, in ORD LAX MSP JFK order")
    parser.add_argument("--address",default="0x"+TARGET,help="Ethereum address to match")
    parser.add_argument("--fixed-order",action="store_true")
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--workers",type=int,default=8)
    args=parser.parse_args()
    if args.self_test:
        synthetic="soon mirror bronze honey indoor slide chair orange miss snake topic movie"
        assert valid_mnemonic(synthetic.split())
        target=eth_address(priv_from_mnemonic(synthetic))
        result=search(("soon","honey","chair","snake"),target,False,args.workers)
        if result!=synthetic:raise AssertionError((result,synthetic))
        print("PASS: synthetic seed found with first-word hints + offline 900m data",flush=True)
    else:
        if args.first_words is None:parser.error("Need --first-words a b c d or --self-test")
        result=search(tuple(args.first_words),args.address.removeprefix("0x").lower(),not args.fixed_order,args.workers)
        if result and args.address.removeprefix("0x").lower()==TARGET:
            recover(result,True)

if __name__=="__main__":main()
