#!/usr/bin/env python3
"""Targeted semantic selection rule, using original APK's investing tip.

Hypothesis: EACH of 4 chosen official what3words/BIP39 triples contains
the same word 'proof' or 'keep', the only content words of the tip present
in both BIP39 and the geographic candidate regions.

Limit: same word in all four groups; search original native airport order.
This rule is inferred, not actually enforced by the APK.
"""
import argparse,itertools,hashlib,sys,multiprocessing as mp,time,os
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/"solver"))
from solve import TARGET,WORDS,WORD_INDEX,priv_from_mnemonic,eth_address,recover
POOLS=[]
ORDERS=[(0,1,2,3)]
def init(pools,all_orders):
    global POOLS,ORDERS
    POOLS=pools
    ORDERS=list(itertools.permutations(range(4))) if all_orders else [(0,1,2,3)]

def test(job):
    order,group0=job
    groups=tuple(POOLS[j] for j in order[1:])
    done=passes=0
    for g1,g2,g3 in itertools.product(*groups):
        indices=group0+g1+g2+g3
        done+=1
        bits=0
        for v in indices:bits=bits<<11|v
        entropy=bits>>4
        if (hashlib.sha256(entropy.to_bytes(16,"big")).digest()[0]>>4)!=(bits&15):continue
        passes+=1
        phrase=" ".join(WORDS[i] for i in indices)
        if eth_address(priv_from_mnemonic(phrase))==TARGET:
            return done,passes,phrase
    return done,passes,None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--word",default="proof",choices=("proof","keep"))
    ap.add_argument("--all-orders",action="store_true")
    ap.add_argument("--workers",type=int,default=8)
    a=ap.parse_args()
    pools=[]
    for name in ("ord","lax","msp","jfk"):
        words=[tuple(row.strip().split(".")) for row in (P/(name+".txt")).read_text().splitlines() if row and not row.startswith("#")]
        filtered=[tuple(WORD_INDEX[w] for w in triple) for triple in words if a.word in triple]
        pools.append(filtered)
    orders=list(itertools.permutations(range(4))) if a.all_orders else [(0,1,2,3)]
    jobs=[(order,first) for order in orders for first in pools[order[0]]]
    combinations=len(orders)
    for p in pools:combinations*=len(p)
    print("Anchor",a.word,"pool sizes",[len(p) for p in pools],"orders",len(orders),
          "total combinations",combinations,flush=True)
    start=time.monotonic(); done=passes=0
    with mp.Pool(a.workers,initializer=init,initargs=(pools,a.all_orders)) as pool:
        for k,(n,v,phrase) in enumerate(pool.imap_unordered(test,jobs,chunksize=1),1):
            done+=n; passes+=v
            if phrase:
                print("ADDRESS MATCH!",phrase,flush=True)
                recover(phrase,True)
                pool.terminate()
                return
            if k%max(1,len(jobs)//10)==0:
                print("Progress",k,"/",len(jobs),"checked",done,"checksum-valid",passes,"elapsed",round(time.monotonic()-start,2),flush=True)
    print("NEGATIVE anchor",a.word,"tested",done,"checksum-valid",passes,
          "elapsed",round(time.monotonic()-start,2),flush=True)

if __name__=="__main__":main()
