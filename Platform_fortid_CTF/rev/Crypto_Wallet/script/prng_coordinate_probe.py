#!/usr/bin/env python3
"""Low-entropy coordinate-PRNG generator hypotheses for Crypto Wallet.

Unlike earlier BIP39-only tests, this generates *arbitrary* what3words
triples by choosing four nearby GPS points with Python random.Random(seed),
then uses the APK's exact buggy checksum (non-BIP39 words may pass).

Model variants:
  disk:    polar sample uniformly across each 900m disk
  square:  independently uniform +/-900m East and North (no radius rejection)
  reject:  independently uniform +/-900m East and North, resample outside disk

All synthetic hypotheses only, no writeups or external solution lookups.
"""
import argparse
import math
import multiprocessing as mp
import random
import sys
import time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE/"whatfreewords-py"),str(HERE.parent/"solver")]
from whatfreewords import WhatFreeWords
from solve import TARGET,apk_checksum,priv_from_mnemonic,eth_address,recover
from generate_pools import AIRPORTS

W=None
TRIES=8
RADIUS=900
MODELS=("disk","square","reject")
COS=[math.cos(math.radians(lat)) for _,(lat,lon) in AIRPORTS]

def init(tries):
    global W,TRIES
    W=WhatFreeWords()
    TRIES=tries

def derive(job):
    seed,mode=job
    rng=random.Random(seed)
    n=valid=0
    for _ in range(TRIES):
        words=[]
        for j,(_,c) in enumerate(AIRPORTS):
            if mode=="disk":
                ang=rng.random()*(2*math.pi)
                rad=RADIUS*math.sqrt(rng.random())
                dx=rad*math.cos(ang)
                dy=rad*math.sin(ang)
            elif mode=="square":
                dx=rng.uniform(-RADIUS,RADIUS)
                dy=rng.uniform(-RADIUS,RADIUS)
            elif mode=="reject":
                for t in range(100):
                    dx=rng.uniform(-RADIUS,RADIUS)
                    dy=rng.uniform(-RADIUS,RADIUS)
                    if dx*dx+dy*dy<=RADIUS*RADIUS:break
            lat,lon=c
            tri=W.latlon2words(lat+dy/111195.080233,lon+dx/(111195.080233*COS[j]))
            words.extend(tri.split("."))
        n+=1
        if not apk_checksum(words):continue
        valid+=1
        phrase=" ".join(words)
        if eth_address(priv_from_mnemonic(phrase))==TARGET:
            return n,valid,(seed,mode,phrase)
    return n,valid,None

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--limit",type=int,default=4096)
    p.add_argument("--tries",type=int,default=8)
    p.add_argument("--workers",type=int,default=8)
    args=p.parse_args()
    jobs=[(i,mode) for i in range(args.limit) for mode in MODELS]
    print("Testing",args.limit,"weak seeds;",len(MODELS),"geospatial PRNG models;",args.tries,
          "attempts per seed; arbitrary what3words words permitted",flush=True)
    t=time.monotonic()
    tested=valid=0
    with mp.Pool(args.workers,initializer=init,initargs=(args.tries,)) as pool:
        for k,(n,v,hit) in enumerate(pool.imap_unordered(derive,jobs,chunksize=8),1):
            tested+=n;valid+=v
            if hit:
                seed,mode,phrase=hit
                print("TARGET FOUND via weak PRNG",seed,mode,"MNEMONIC:",phrase,flush=True)
                recover(phrase,True)
                pool.terminate();return
            if k%max(1,len(jobs)//8)==0:
                print("Progress",k,"/",len(jobs),"trials",tested,"checksum valid",valid,
                      "elapsed",round(time.monotonic()-t,2),flush=True)
    print("No match after",tested,"geographic 12-word phrases;",valid,
          "APK-checksum accepted; time",round(time.monotonic()-t,2),"s",flush=True)

if __name__=="__main__":main()
