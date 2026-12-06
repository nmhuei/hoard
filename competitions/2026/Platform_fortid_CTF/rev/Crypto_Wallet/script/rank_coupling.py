#!/usr/bin/env python3
"""Independent rank-coupling rules for the four what3words airport pools.

For every airport, sort its 900m all-BIP39 triples by one of:
nearest/farthest, lexicographic, latitude/longitude, third word,
sha256(triple). Try the SAME RANK across airports with 24 permutations.
No challenge writeups or known solution resources.
"""
import argparse,hashlib,itertools,math,multiprocessing as mp,time,sys,os
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path[:0]=[str(P/"whatfreewords-py"),str(P.parent/"solver")]
from whatfreewords import WhatFreeWords
from solve import WORDS,WORD_INDEX,TARGET,apk_checksum,priv_from_mnemonic,eth_address,recover
from generate_pools import AIRPORTS

NAMES=("ord","lax","msp","jfk")
DATA=[]
def init(data):
    global DATA
    DATA=data
def worker(item):
    label,k=item
    triple=[DATA[label][j][k] for j in range(4)]
    checked=passed=0
    for order in itertools.permutations(range(4)):
        indices=tuple(v for j in order for v in triple[j])
        full=0
        for v in indices: full=(full<<11)|v
        checked+=1
        if (hashlib.sha256((full>>4).to_bytes(16,'big')).digest()[0]>>4)!=(full&15):continue
        passed+=1
        phrase=" ".join(WORDS[v] for v in indices)
        if eth_address(priv_from_mnemonic(phrase))==TARGET:
            return label,k,checked,passed,phrase
    return label,k,checked,passed,None

def dist(center,q):
    a,b=center;c,d=q
    return math.hypot((a-c)*111195.08,(b-d)*111195.08*math.cos(math.radians(a)))

def main():
    w3w=WhatFreeWords()
    data={}
    keys={
        "nearest":lambda t:t[1],
        "farthest":lambda t:-t[1],
        "alphabetical":lambda t:t[0],
        "thirdword":lambda t:(t[0].split(".")[2],t[0]),
        "latitude":lambda t:t[2],
        "longitude":lambda t:t[3],
        "hashorder":lambda t:hashlib.sha256(t[0].encode()).digest(),
    }
    listings=[]
    for name,point in AIRPORTS:
        rows=[]
        for line in (P/f"{name}.txt").read_text().splitlines():
            if not line or line.startswith("#"):continue
            q=w3w.words2latlon(line)
            distance=dist(point,q)
            if distance<=900:rows.append((line,distance,q[0],q[1]))
        listings.append(rows)
    for label,key in keys.items():
        data[label]=[]
        for rows in listings:
            sortedrows=sorted(rows,key=key)
            data[label].append([tuple(WORD_INDEX[w] for w in row[0].split(".")) for row in sortedrows])
    jobs=[(label,k) for label in keys for k in range(min(map(len,data[label])))]
    print("Airport pools",[len(t) for t in listings],"sort rules",list(keys),"rank jobs",len(jobs),"orders each 24",flush=True)
    start=time.monotonic()
    complete=checked=passed=0
    with mp.Pool(processes=8,initializer=init,initargs=(data,)) as pool:
        for label,k,n,v,phrase in pool.imap_unordered(worker,jobs,chunksize=64):
            complete+=1;checked+=n;passed+=v
            if phrase:
                print("REAL ADDRESS MATCH",label,k,phrase,flush=True)
                recover(phrase,True)
                pool.terminate();return
            if complete%max(1,len(jobs)//12)==0:
                print("Progress",complete,"/",len(jobs),"checks",checked,"wallet derivations",passed,"elapsed",round(time.monotonic()-start,2),flush=True)
    print("No matching wallet; ranks",len(jobs),"phrases",checked,"BIP39-valid",passed,"elapsed",round(time.monotonic()-start,2),flush=True)
if __name__=="__main__":main()
