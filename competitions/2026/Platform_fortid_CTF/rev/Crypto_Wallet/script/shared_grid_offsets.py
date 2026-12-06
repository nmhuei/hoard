#!/usr/bin/env python3
"""Test identical integer what3words 3m-grid-cell offsets for all 4 airports.

Distinct from floating GPS offsets: each original coordinate has a square
index x,y inside WhatFreeWords 1/24-degree block, and we use equal signed
(delta-x, delta-y) for the four centers, with exact 900m checks.
"""
import itertools,math,sys,time
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path[:0]=[str(P/"whatfreewords-py"),str(P.parent/"solver")]
from whatfreewords import WhatFreeWords
from solve import WORDS,WORD_INDEX,apk_checksum,priv_from_mnemonic,eth_address,TARGET,recover
from generate_pools import AIRPORTS
w=WhatFreeWords()
bases=[w.latlon2XYxy(lat,lon) for _,(lat,lon) in AIRPORTS]
print("Base XYxy",bases,flush=True)
good=set(WORD_INDEX)
dist=lambda lat,lon,a,b:math.hypot((a-lat)*111195.08,(b-lon)*111195.08*math.cos(math.radians(lat)))
orders=tuple(itertools.permutations(range(4)))
lookups={}
for j,(name,coords) in enumerate(AIRPORTS):
    X,Y,x,y=bases[j]
    boundary=w.W(Y)
    valid={}
    q=w.XY2q(X,Y)
    for dx in range(-350,351):
        xx=x+dx
        if xx<0 or xx>=boundary:continue
        for dy in range(-350,351):
            yy=y+dy
            if yy<0 or yy>=1546:continue
            a=(Y+(yy+0.5)/1546)/24-90
            b=(X+(xx+0.5)/boundary)/24-180
            if dist(*coords,a,b)>900:continue
            triple=w.m2ijk(w.n2m(q+1546*xx+yy))
            if all(w.num2word[v] in good for v in triple):
                valid[(dx,dy)]=tuple(WORD_INDEX[w.num2word[v]] for v in triple)
    lookups[j]=valid
    print(name,"valid geographic offsets:",len(valid),flush=True)
inter=set.intersection(*(set(lookups[j]) for j in range(4)))
print("Exact common cell-index offsets:",len(inter),flush=True)
count=passes=0
for dx,dy in sorted(inter):
    t=[lookups[j][(dx,dy)] for j in range(4)]
    print("All-four valid offset",dx,dy,"triples",[".".join(WORDS[v] for v in group) for group in t],flush=True)
    for order in orders:
        ids=tuple(v for j in order for v in t[j])
        count+=1
        phrase=" ".join(WORDS[v] for v in ids)
        if not apk_checksum(phrase.split()):continue
        passes+=1
        address=eth_address(priv_from_mnemonic(phrase))
        print("Checksum-valid",order,phrase,"Address:",address,flush=True)
        if address==TARGET:
            print("TARGET FOUND",flush=True);recover(phrase,True);raise SystemExit
print("NO MATCH, checked",count,"phrases,",passes,"checksum-valid.")
