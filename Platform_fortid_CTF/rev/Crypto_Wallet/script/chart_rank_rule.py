#!/usr/bin/env python3
"""Test chart trend samples as percentile selectors into four geo triple pools.

12 samples grouped into four triples; each subarray chooses one percentile
under first/middle/last/mean/min/max reductions, and location candidates
sorted by either GPS proximity or alphabetic 3-word address.
Try nearest seven ranks around each predicted chart-selected percentile
and all 24 orders, checking BIP39 then ETH wallet.

This is a speculative hypothesis, not an enforced APK predicate.
No challenge writeups, internet solution lookups, or candidate answer leaks.
"""
import hashlib,itertools,math,multiprocessing as mp,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"script"
sys.path[:0]=[str(HERE/"whatfreewords-py"),str(ROOT/"solver")]
from whatfreewords import WhatFreeWords
from solve import WORDS,WORD_INDEX,TARGET,priv_from_mnemonic,eth_address,recover
from generate_pools import AIRPORTS

GRAPH=[.34,.29,.42,.38,.57,.51,.64,.60,.75,.70,.84,.93]
GROUPS=[GRAPH[i:i+3] for i in range(0,12,3)]
W=WhatFreeWords()
WALLETS=[]
def init(data):global WALLETS;WALLETS=data

def task(job):
    chart_rule,sort_rule,first=job
    pools=WALLETS[(chart_rule,sort_rule)]
    valid=0
    checked=0
    for other in itertools.product(*pools[1:]):
        combo=(first,)+other
        for perm in itertools.permutations(range(4)):
            inds=tuple(v for i in perm for v in combo[i])
            bits=0
            for x in inds:bits=(bits<<11)|x
            checked+=1
            if (hashlib.sha256((bits>>4).to_bytes(16,'big')).digest()[0]>>4)!=(bits&15):continue
            valid+=1
            phrase=" ".join(WORDS[j] for j in inds)
            if eth_address(priv_from_mnemonic(phrase))==TARGET:
                return checked,valid,phrase
    return checked,valid,None

def distance(a,b):
    lat,lon=a;clat,clon=b
    return math.hypot((lat-clat)*111195.08,(lon-clon)*111195.08*math.cos(math.radians(lat)))

def main():
    centers=[c for code,c in AIRPORTS]
    base={}
    for name,center in AIRPORTS:
        rows=[]
        for line in (HERE/f"{name}.txt").read_text().splitlines():
            if not line or line.startswith("#"):continue
            loc=W.words2latlon(line)
            if distance(center,loc)>900:continue
            rows.append((line,distance(center,loc)))
        base[name]=rows
    rankops={"first":lambda t:t[0],"middle":lambda t:t[1],"last":lambda t:t[2],
             "average":lambda t:sum(t)/3,"min":min,"max":max}
    pools={}
    for label,rule in rankops.items():
        fractions=[rule(group) for group in GROUPS]
        for sort in ("near","lex"):
            selected=[]
            for j,(name,_) in enumerate(AIRPORTS):
                rows=sorted(base[name],key=(lambda x:x[1]) if sort=="near" else (lambda x:x[0]))
                center=int(fractions[j]*(len(rows)-1))
                positions=range(max(0,center-3),min(len(rows),center+4))
                selected.append([tuple(WORD_INDEX[x] for x in rows[k][0].split(".")) for k in positions])
            pools[(label,sort)]=selected
    jobs=[(label,sort,p0) for (label,sort),group in pools.items() for p0 in group[0]]
    print("Testing 12 chart-percentile selector heuristics, seven rank offsets per location; jobs",len(jobs),flush=True)
    t=time.monotonic()
    checked=valid=0
    with mp.Pool(8,initializer=init,initargs=(pools,)) as pool:
        for i,(n,v,match) in enumerate(pool.imap_unordered(task,jobs,chunksize=1),1):
            checked+=n;valid+=v
            if match:
                print("TARGET WALLET MATCH",match,flush=True)
                recover(match,True);pool.terminate();return
            if i % 21==0:print("Progress",i,"/",len(jobs),"checked",checked,"checksum",valid,flush=True)
    print("No target after",checked,"chart-percentile candidates;",valid,"BIP39-valid addresses;",round(time.monotonic()-t,2),"s",flush=True)
if __name__=="__main__":main()
