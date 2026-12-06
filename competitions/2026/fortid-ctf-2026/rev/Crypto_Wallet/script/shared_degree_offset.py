#!/usr/bin/env python3
"""Test a single shared (delta-latitude, delta-longitude) in degree units.

A distinct rule from the previous shared EAST/NORTH meter displacement:
each airport gets exactly the same offsets in GPS decimal degrees.
This scan enumerates an integer lattice of offsets at 1m-on-equator
spacing, retaining only offsets within 900m of all four airports.
It validates original BIP39, all 24 group orders, and target Ethereum wallet.
"""
import math,sys,time,itertools
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path[:0]=[str(P/"whatfreewords-py"),str(P.parent/"solver")]
from whatfreewords import WhatFreeWords
from solve import WORD_INDEX,TARGET,apk_checksum,priv_from_mnemonic,eth_address,recover
from generate_pools import AIRPORTS
METERS_PER_DEGREE=111195.080233
RADIUS=900.0
STEPS=(1.0,0.5)
W=WhatFreeWords()
AIR=[p for _,p in AIRPORTS]
def run(step):
    t=time.monotonic()
    bound=math.ceil(RADIUS/step)
    visited=set()
    counters=[0,0,0,0,0,0,0]
    # For shared degree offsets, LAX longitude is largest physical distance.
    coslat=max(math.cos(math.radians(lat)) for lat,lon in AIR)
    for north_index in range(-bound,bound+1):
        north=north_index*step
        edge=math.sqrt(max(0,RADIUS**2-north*north))
        xmax=int(edge/(step*coslat))
        for east_index in range(-xmax,xmax+1):
            east_eq=east_index*step
            counters[0]+=1
            groups=[]
            for (lat,lon) in AIR:
                lat2=lat+north/METERS_PER_DEGREE
                lon2=lon+east_eq/METERS_PER_DEGREE
                words=W.latlon2words(lat2,lon2).split('.')
                if not all(word in WORD_INDEX for word in words):
                    break
                groups.append(words)
            counters[len(groups)+1]+=1
            if len(groups)!=4:continue
            for order in itertools.permutations(range(4)):
                phrase=' '.join(word for j in order for word in groups[j])
                if phrase in visited:continue
                visited.add(phrase)
                if not apk_checksum(phrase.split()):continue
                counters[6]+=1
                addr=eth_address(priv_from_mnemonic(phrase))
                if addr==TARGET:
                    print('REAL TARGET MATCH',phrase,flush=True)
                    recover(phrase,True)
                    return True
        if north_index%(max(1,bound//6))==0:
            print('progress step',step,'north',north,'offsets',counters[0],'complete-groups',counters[5],flush=True)
    print('DONE step',step,'offsets',counters[0],'all-four-BIP39-offsets',counters[5],
          'unique phrases',len(visited),'checksum-pass',counters[6],
          'seconds',round(time.monotonic()-t,2),flush=True)
    return False
if __name__=='__main__':
    for step in STEPS:
        if run(step):break
