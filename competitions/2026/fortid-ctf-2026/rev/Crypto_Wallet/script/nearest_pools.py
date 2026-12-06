#!/usr/bin/env python3
"""Sort geographic what3words/BIP39 candidates by distance to each target airport.

Use `python3 script/nearest_pools.py 20` to materialize four rank-prioritized pools.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"whatfreewords-py"))
from whatfreewords import WhatFreeWords
from generate_pools import AIRPORTS

BASE=Path(__file__).resolve().parent
w=WhatFreeWords()

def meters(a,b,c,d):
    phi=math.radians((a+c)/2)
    dx=math.radians(d-b)*math.cos(phi)
    dy=math.radians(c-a)
    return 2*6371008.8*math.asin(min(1.0,math.hypot(dx,dy)/2))

def main(n):
    for airport,(lat,lon) in AIRPORTS:
        source=BASE/(airport+".txt")
        addresses=[x.strip() for x in source.read_text().splitlines() if x.strip() and not x.startswith("#")]
        enriched=[]
        for code in addresses:
            cla,clo=w.words2latlon(code)
            enriched.append((meters(lat,lon,cla,clo),code))
        enriched.sort()
        path=BASE/f"{airport}_nearest_{n}.txt"
        path.write_text("\n".join(code for dist,code in enriched[:n])+"\n")
        print(f"{airport}  {len(enriched)} candidates; closest: {enriched[0]}, {n}-th: {enriched[min(n,len(enriched))-1]}, wrote {path}",flush=True)
        print(" ",[(round(d,1),s) for d,s in enriched[:5]])
if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 20)
