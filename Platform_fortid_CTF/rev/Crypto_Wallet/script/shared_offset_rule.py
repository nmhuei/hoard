#!/usr/bin/env python3
"""Rule hypothesis: identical (east,north) offset from all four airport GPS points.

This is not enforced by the APK; test whether it was an author's mnemonic
construction method. Iterate offsets on an evenly spaced 2d meter lattice,
using offline WhatFreeWords conversion, and filter progressively by BIP39.

Optional --non-bip39 uses APK-specific checksum for all-what3words inputs,
but this can produce a very large candidate set and is not default.
"""
import argparse
import itertools
import math
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"script"
sys.path.insert(0,str(HERE/"whatfreewords-py"))
sys.path.insert(0,str(ROOT/"solver"))
from whatfreewords import WhatFreeWords
from solve import WORD_INDEX,apk_checksum,priv_from_mnemonic,eth_address,TARGET,recover
from generate_pools import AIRPORTS

DEG_M=111195.080233

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--radius",type=float,default=900)
    p.add_argument("--step",type=float,default=3)
    p.add_argument("--allow-nonstandard",action="store_true",help="Try APK-accepted phrases containing non-BIP39 words")
    p.add_argument("--all-orders",action="store_true",default=True)
    p.add_argument("--fixed-order",action="store_true")
    args=p.parse_args()
    w3w=WhatFreeWords()
    airport_coords=[v for _,v in AIRPORTS]
    radii=[1/(DEG_M*math.cos(math.radians(lat))) for lat,lon in airport_coords]
    offsets=[1/DEG_M for _ in airport_coords]
    valid=set(WORD_INDEX)
    n=int(math.ceil(args.radius/args.step))
    orders=[tuple(range(4))] if args.fixed_order else list(itertools.permutations(range(4)))
    count=0
    triple1=other=full=checksum=checked=0
    start=time.monotonic()
    found=[]
    used=set()
    for iy in range(-n,n+1):
        north=iy*args.step
        for ix in range(-n,n+1):
            east=ix*args.step
            if east*east+north*north>args.radius*args.radius:
                continue
            count+=1
            triples=[]
            for airport in range(4):
                lat,lon=airport_coords[airport]
                words=w3w.latlon2words(lat+north*offsets[airport],lon+east*radii[airport]).split(".")
                if not args.allow_nonstandard and any(word not in valid for word in words):
                    break
                triples.append(words)
            if not triples:continue
            triple1+=1
            if len(triples)>1:other+=1
            if len(triples)!=4:continue
            full+=1
            for order in orders:
                phrase=" ".join(word for j in order for word in triples[j])
                if phrase in used:continue
                used.add(phrase)
                checked+=1
                if not apk_checksum(phrase.split()):
                    continue
                checksum+=1
                address=eth_address(priv_from_mnemonic(phrase))
                found.append((round(east,3),round(north,3),order,phrase,address))
                print("VALID",len(found),"OFFSET east/north",east,north,"order",order,"address",address,
                    "MATCH",address==TARGET,"mnemonic",phrase,flush=True)
                if address==TARGET:
                    print("REAL TARGET MATCH",flush=True)
                    recover(phrase,True)
                    return
        if iy % max(1,n//8)==0:
            print("PROGRESS north=",north,"offsets",count,"first triple valid",triple1,
                  "four triples valid",full,"checksum valid",checksum,
                  "seconds",round(time.monotonic()-start,2),flush=True)
    print("FINISHED: scanned",count,"offset points; first triple BIP39",triple1,
          "two-first groups",other,"all 4 triples BIP39",full,"unique ordered",checked,
          "checksum matches",checksum,
          "time",round(time.monotonic()-start,2),"seconds",flush=True)

if __name__=="__main__":main()
