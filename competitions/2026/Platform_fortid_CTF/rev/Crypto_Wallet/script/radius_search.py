#!/usr/bin/env python3
"""Complete small-radius four-airport Cartesian search, all 24 permutations.

This is exact within radius (for BIP39-compatible 3-word addresses) using
the archived offline what3words mapping and each square's center point.

Example:
  python3 script/radius_search.py --radius 30 --workers 8
  python3 script/radius_search.py --radius 50 --workers 8
"""
import argparse
import hashlib
import itertools
import math
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"script"
sys.path.insert(0,str(HERE/"whatfreewords-py"))
sys.path.insert(0,str(ROOT/"solver"))
from whatfreewords import WhatFreeWords
from solve import WORDS,WORD_INDEX,TARGET,eth_address,priv_from_mnemonic,recover
from generate_pools import AIRPORTS

POOLS=[]
def init(p):
    global POOLS
    POOLS=p

def worker(task):
    order,p0=task
    p1,p2,p3=[POOLS[j] for j in order[1:]]
    checked=passed=0
    for t1,t2,t3 in itertools.product(p1,p2,p3):
        idx=p0+t1+t2+t3
        checked+=1
        bits=0
        for v in idx:bits=(bits<<11)|v
        if (hashlib.sha256((bits>>4).to_bytes(16,"big")).digest()[0]>>4)!=(bits&15):continue
        passed+=1
        phrase=" ".join(WORDS[v] for v in idx)
        if eth_address(priv_from_mnemonic(phrase))==TARGET:
            return checked,passed,phrase
    return checked,passed,None

def haversine(a,b):
    p1,p2=map(math.radians,(a[0],b[0]))
    da=math.radians(b[0]-a[0]);db=math.radians(b[1]-a[1])
    h=math.sin(da/2)**2+math.cos(p1)*math.cos(p2)*math.sin(db/2)**2
    return 2*6371008.8*math.asin(min(1,math.sqrt(h)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--radius",type=float,default=30)
    p.add_argument("--workers",type=int,default=8)
    p.add_argument("--fixed-order",action="store_true")
    a=p.parse_args()
    w3w=WhatFreeWords()
    pools=[]
    for name,target in AIRPORTS:
        pool=[]
        for line in (HERE/f"{name}.txt").read_text().splitlines():
            if not line or line.startswith("#"):continue
            t=line.strip().split(".")
            if haversine(w3w.words2latlon(line),target)<=a.radius:
                pool.append(tuple(WORD_INDEX[z] for z in t))
        pools.append(pool)
    perms=[(0,1,2,3)] if a.fixed_order else list(itertools.permutations(range(4)))
    jobs=[(order,first) for order in perms for first in pools[order[0]]]
    size=len(perms)
    for pool in pools:size*=len(pool)
    print("Radius",a.radius,"pool sizes",[len(x) for x in pools],"permutations",len(perms),"combinations",size,flush=True)
    start=time.monotonic()
    total=passed=0
    with mp.Pool(min(a.workers,os.cpu_count() or 2),initializer=init,initargs=(pools,)) as pool:
        for i,(checked,valid,found) in enumerate(pool.imap_unordered(worker,jobs,chunksize=1),1):
            total+=checked;passed+=valid
            if found:
                print("TARGET MATCH",found,flush=True)
                recover(found,True)
                pool.terminate();return
            if i % max(1,len(jobs)//8)==0:
                print("Progress",i,"/",len(jobs),"checked",total,"checksum",passed,"s",round(time.monotonic()-start,1),flush=True)
    print("Exhausted; no target after",total,"combinations;",passed,"BIP39 checksum passes;",round(time.monotonic()-start,1),"s",flush=True)
if __name__=="__main__":main()
