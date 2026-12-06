#!/usr/bin/env python3
"""Test reproducible low-entropy PRNG selection from four what3words airports.

Simulate a developer generating a BIP39 recovery phrase by using
random.Random(seed) to select one nearby valid triple per airport and
repeating until the 12-word checksum holds.

This does NOT claim any evidence that the author used Python random.
It tests a bounded explicit hypothesis and checks exact target address.
No challenge solution or writeups are consulted.
"""
import argparse,hashlib,itertools,multiprocessing as mp,random,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"solver"))
sys.path.insert(0,str(HERE/"whatfreewords-py"))
from whatfreewords import WhatFreeWords
from solve import WORDS,WORD_INDEX,priv_from_mnemonic,eth_address,TARGET,recover
from generate_pools import AIRPORTS

POOLS=[]
TRIES=32
ALL_ORDERS=False
ORDERINGS=[(0,1,2,3)]
def init(pools,tries,allorders):
    global POOLS,TRIES,ALL_ORDERS,ORDERINGS
    POOLS=pools;TRIES=tries;ALL_ORDERS=allorders
    ORDERINGS=list(itertools.permutations(range(4))) if allorders else [(0,1,2,3)]

def isvalid(inds):
    bits=0
    for w in inds:bits=bits<<11|w
    return (hashlib.sha256((bits>>4).to_bytes(16,"big")).digest()[0]>>4)==(bits&15)

def worker(item):
    seed,style=item
    rng=random.Random(seed)
    checked=wallets=0
    pools=POOLS[style]
    for _ in range(TRIES):
        groups=[pool[rng.randrange(len(pool))] for pool in pools]
        for order in ORDERINGS:
            idx=groups[order[0]]+groups[order[1]]+groups[order[2]]+groups[order[3]]
            checked+=1
            if not isvalid(idx):continue
            wallets+=1
            phrase=" ".join(WORDS[k] for k in idx)
            if eth_address(priv_from_mnemonic(phrase))==TARGET:
                return checked,wallets,(seed,style,phrase)
    return checked,wallets,None

def distance(a,b):
    lat,lon=a;clat,clon=b
    import math
    return math.hypot((lat-clat)*111195.08,(lon-clon)*111195.08*math.cos(math.radians(lat)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--limit",type=int,default=4096)
    p.add_argument("--tries",type=int,default=64)
    p.add_argument("--workers",type=int,default=8)
    p.add_argument("--all-orders",action="store_true")
    a=p.parse_args()
    w=WhatFreeWords()
    geo=[]
    lex=[]
    for airport,point in AIRPORTS:
        geolist=[]
        for row in (HERE/f"{airport}.txt").read_text().splitlines():
            if not row or row.startswith("#"):continue
            pos=w.words2latlon(row)
            d=distance(point,pos)
            if d>900:continue
            word_ids=tuple(WORD_INDEX[x] for x in row.split("."))
            geolist.append((d,row,word_ids))
        geo.append([x[2] for x in sorted(geolist,key=lambda x:x[0])])
        lex.append([x[2] for x in sorted(geolist,key=lambda x:x[1])])
    pools={"geo":geo,"lex":lex}
    print("POOL SIZE",[len(q) for q in geo],"seeds",a.limit,"draw attempts",a.tries,
          "ordering mode","all24" if a.all_orders else "native",flush=True)
    jobs=[(seed,style) for seed in range(a.limit) for style in pools]
    done=checks=wallets=0;t=time.monotonic()
    with mp.Pool(a.workers,initializer=init,initargs=(pools,a.tries,a.all_orders)) as pool:
        for n,v,found in pool.imap_unordered(worker,jobs,chunksize=8):
            done+=1;checks+=n;wallets+=v
            if found:
                seed,style,phrase=found
                print("FOUND seed/style",seed,style,"PHRASE",phrase,flush=True)
                recover(phrase,True)
                pool.terminate();return
            if done%max(1,len(jobs)//8)==0:
                print("Progress",done,"/",len(jobs),"tested",checks,"wallet derivations",wallets,
                      "elapsed",round(time.monotonic()-t,1),flush=True)
    print("No matching wallet from",a.limit,"Python seeds x 2 pool orderings x",a.tries,
          "tries: checked",checks,"checksum valid",wallets,"seconds",round(time.monotonic()-t,1),flush=True)
if __name__=="__main__":main()
