#!/usr/bin/env python3
"""Rule hypothesis: the four what3words triples share a word in one position.

Choose geographically nearest 1/2/3 triples bearing a given shared word,
test all 24 airport orderings, checksum, BIP32 wallet. No writeups.
"""
import argparse
import itertools
import multiprocessing as mp
import math
import os
import sys
import time
from collections import defaultdict
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(HERE/"whatfreewords-py"))
sys.path.insert(0,str(ROOT/"solver"))
from whatfreewords import WhatFreeWords
from solve import WORD_INDEX,apk_checksum,priv_from_mnemonic,eth_address,TARGET,recover
from generate_pools import AIRPORTS

DATA=[]
def init(data):
    global DATA
    DATA=data

def task(item):
    pos,word,perms=item
    groups=[DATA[pos][j][word] for j in range(4)]
    checked=passed=0
    for combo in itertools.product(*groups):
        for perm in perms:
            words=tuple(w for j in perm for w in combo[j])
            checked+=1
            if not apk_checksum(words):continue
            passed+=1
            phrase=" ".join(words)
            if eth_address(priv_from_mnemonic(phrase))==TARGET:
                return checked,passed,phrase
    return checked,passed,None

def haversine(center,q):
    a,b=center;c,d=q
    R=6371008.8
    a,c,b,d=map(math.radians,(a,c,b,d))
    x=math.sin((c-a)/2)**2+math.cos(a)*math.cos(c)*math.sin((d-b)/2)**2
    return 2*R*math.asin(math.sqrt(x))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--top",type=int,default=2)
    ap.add_argument("--workers",type=int,default=8)
    ap.add_argument("--fixed-order",action="store_true")
    a=ap.parse_args()
    w3w=WhatFreeWords()
    by_position=[[defaultdict(list) for _ in range(4)] for _ in range(3)]
    for j,(code,center) in enumerate(AIRPORTS):
        source=HERE/(code+".txt")
        for row in source.read_text().splitlines():
            row=row.strip()
            if not row or row.startswith("#"):continue
            triple=tuple(row.split("."))
            if any(t not in WORD_INDEX for t in triple):continue
            coords=w3w.words2latlon(row)
            dist=haversine(center,coords)
            if dist>900:continue
            for pos in range(3):
                by_position[pos][j][triple[pos]].append((dist,triple))
    for pos in range(3):
        for j in range(4):
            for word,values in by_position[pos][j].items():
                values.sort()
                by_position[pos][j][word]=[tri for _,tri in values[:a.top]]
    perms=[(0,1,2,3)] if a.fixed_order else list(itertools.permutations(range(4)))
    jobs=[]
    for pos in range(3):
        shared=set.intersection(*(set(by_position[pos][j]) for j in range(4)))
        print("position",pos,"shared BIP39 words:",len(shared),flush=True)
        for word in shared:
            jobs.append((pos,word,perms))
    expected=sum(len(by_position[pos][0][word])*len(by_position[pos][1][word])*len(by_position[pos][2][word])*len(by_position[pos][3][word])*len(perms) for pos,word,_ in jobs)
    print("Candidate phrases",expected,"jobs",len(jobs),"top per common word",a.top,flush=True)
    checked=passed=0;start=time.monotonic()
    with mp.Pool(a.workers,initializer=init,initargs=(by_position,)) as pool:
        for k,(c,v,phrase) in enumerate(pool.imap_unordered(task,jobs,chunksize=10),1):
            checked+=c;passed+=v
            if phrase:
                print("TARGET FOUND",phrase,flush=True)
                recover(phrase,verbose=True)
                pool.terminate();return
            if k%max(1,len(jobs)//10)==0:
                print("Progress",k,"/",len(jobs),"checked",checked,"checksum passes",passed,"seconds",round(time.monotonic()-start,1),flush=True)
    print("No matching wallet",checked,"phrases",passed,"valid checksums",round(time.monotonic()-start,1),"seconds",flush=True)

if __name__=="__main__":main()
