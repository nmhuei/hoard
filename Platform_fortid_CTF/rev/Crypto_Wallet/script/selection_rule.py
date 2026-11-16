#!/usr/bin/env python3
"""Formal expected geospatial rule for FortID Crypto Wallet challenge.

This implements the rule *implied by* code comments and parameter (900m),
NOT the actual shipped validation: PendingPartnershipVicinityService in APK
unconditionally returns true, so geospatial proximity is not checked.

Select four what3words triples T0..T3 in arbitrary order, with a bijection
to ORD, LAX, MSP, JFK of center distances <=900m, lowercase ascii input,
then satisfy APK checksum and target Ethereum address, and AES-GCM tag.

Demonstrate two geographically valid/checksum-valid but wrong wallets.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import math
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"script"/"whatfreewords-py"))
sys.path.insert(0,str(ROOT/"solver"))
from whatfreewords import WhatFreeWords
from solve import WORDS, WORD_INDEX, TARGET, apk_checksum, valid_mnemonic, eth_address, priv_from_mnemonic
from generate_pools import AIRPORTS

R=6371008.8
DISTANCE_LIMIT=900.0

def distance_m(lat1,lon1,lat2,lon2):
    a1,a2=map(math.radians,(lat1,lat2))
    da=a2-a1
    db=math.radians(lon2-lon1)
    h=math.sin(da/2)**2+math.cos(a1)*math.cos(a2)*math.sin(db/2)**2
    return 2*R*math.asin(min(1.0,math.sqrt(h)))

def original_rule(triples,w3w):
    """Return airport permutation and distances or None, independent of word order."""
    if len(triples)!=4:return None
    try:
        coords=[w3w.words2latlon(".".join(g)) for g in triples]
    except (KeyError,ValueError,IndexError):
        return None
    d=[[distance_m(*coords[i],*center) for _,center in AIRPORTS] for i in range(4)]
    for perm in itertools.permutations(range(4)):
        if all(d[i][perm[i]]<=DISTANCE_LIMIT for i in range(4)):
            return perm,[d[i][perm[i]] for i in range(4)]
    return None

def validate(triples,w3w):
    if len(triples)!=4 or any(len(g)!=3 for g in triples):return None
    words=tuple(itertools.chain.from_iterable(triples))
    if any(not w.isascii() or not w.isalpha() or w != w.lower() for w in words):
        return None
    matching=original_rule(triples,w3w)
    if matching is None:return None
    checksum=apk_checksum(words)
    if not checksum:return None
    phrase=" ".join(words)
    addr=eth_address(priv_from_mnemonic(phrase))
    return {"matching":matching,"checksum":checksum,
            "strict_bip39":valid_mnemonic(words),
            "address":addr,"address_matches":addr==TARGET,
            "phrase":phrase}

def pool(name,w3w):
    file=ROOT/"script"/(name+".txt")
    items=[]
    center=dict(AIRPORTS)[name]
    for row in file.read_text().splitlines():
        if row.startswith("#") or not row.strip():continue
        s=row.strip()
        words=tuple(s.split("."))
        if len(words)!=3 or any(w not in WORD_INDEX for w in words):continue
        try:pos=w3w.words2latlon(s)
        except (ValueError,KeyError):continue
        d=distance_m(*center,*pos)
        if d<=DISTANCE_LIMIT:items.append((d,words))
    return sorted(items)

def find_example(w3w,limit=2):
    lists=[pool(name,w3w) for name,_ in AIRPORTS]
    print("Strict 900m pool sizes:",[len(g) for g in lists],flush=True)
    # Take 3 nearest BIP39-safe triples for each of first three airports.
    # The last airport is searched nearest-first to make the earliest
    # checksum-valid combination deterministic.
    found=[]
    for g0,g1,g2 in itertools.product(*[q[:3] for q in lists[:3]]):
        first=g0[1]+g1[1]+g2[1]
        for _,g3 in lists[3]:
            words=first+g3
            if not apk_checksum(words):continue
            result=validate([g0[1],g1[1],g2[1],g3],w3w)
            if result and not result["address_matches"]:
                found.append(result)
                if len(found)>=limit:return found
    return found

def main():
    w3w=WhatFreeWords()
    print("Exact w3w demo:",w3w.latlon2words(51.520847,-0.195521),flush=True)
    examples=find_example(w3w)
    for i,r in enumerate(examples,1):
        perm,dist=r["matching"]
        print("Example",i,"[geospatial match, APK checksum, strict BIP39]:",
              r["checksum"],r["strict_bip39"],flush=True)
        print("    ",r["phrase"],flush=True)
        print("    ",[(AIRPORTS[j][0].upper(),round(d,2)) for j,d in zip(perm,dist)],flush=True)
        print("    Address:",r["address"],"target?",r["address_matches"],flush=True)
    print("NOTE: passing proximity+checksum DOES NOT determine target key.",flush=True)

if __name__=="__main__":main()
