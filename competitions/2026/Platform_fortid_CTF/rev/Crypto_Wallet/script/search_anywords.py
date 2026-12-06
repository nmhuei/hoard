#!/usr/bin/env python3
"""Search geolocated what3words phrases, including non-BIP39 words accepted by APK.

python3 script/search_anywords.py --top 20 --permute --workers 8
python3 script/search_anywords.py --top 50 --workers 8
"""
import argparse
import hashlib
import itertools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"script"
sys.path.insert(0,str(ROOT/"solver"))
from solve import WORD_INDEX, WORDS, TARGET, priv_from_mnemonic, eth_address, NONCE, CIPHERTEXT, DOMAIN, AAD
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

WORDS_PER_GROUP = []

def init(pools):
    global WORDS_PER_GROUP
    WORDS_PER_GROUP=pools

def check(indices):
    if len(indices)==12:
        num=0
        for x in indices:num=(num<<11)|x
        ent=num>>4
        checksum=num&15
    else:
        if len(indices)>11:raise ValueError(len(indices))
        num=0
        for x in indices:num=(num<<11)|x
        ent=num << (128 - 11*len(indices))
        checksum=0
    return hashlib.sha256(ent.to_bytes(16,"big")).digest()[0] >> 4 == checksum

def worker(task):
    order, first=task
    pools=[WORDS_PER_GROUP[x] for x in order]
    first_words,first_indices=first
    checked=passed=0
    for g1,g2,g3 in itertools.product(*pools[1:]):
        groups=(first,g1,g2,g3)
        words=first_words+g1[0]+g2[0]+g3[0]
        indices=first_indices+g1[1]+g2[1]+g3[1]
        checked+=1
        if not check(indices):continue
        passed+=1
        mnemonic=" ".join(words)
        priv=priv_from_mnemonic(mnemonic)
        if eth_address(priv)==TARGET:
            flag=AESGCM(hashlib.sha256(priv+DOMAIN).digest()).decrypt(NONCE,CIPHERTEXT,AAD).decode()
            return {"mnemonic":mnemonic,"flag":flag,"checked":checked,"passed":passed}
    return {"checked":checked,"passed":passed}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--top",type=int,default=20)
    p.add_argument("--permute",action="store_true")
    p.add_argument("--workers",type=int,default=min(8,os.cpu_count() or 2))
    args=p.parse_args()
    names=("ord","lax","msp","jfk")
    pools=[]
    for name in names:
        path=HERE/f"{name}_any_nearest_{args.top}.txt"
        if not path.exists():raise FileNotFoundError(f"Run python3 script/generate_nearest_anywords.py {args.top} first")
        groups=[]
        for line in path.read_text().splitlines():
            word_tuple=tuple(line.strip().split("."))
            if len(word_tuple)!=3 or not all(x.isascii() and x.isalpha() for x in word_tuple):continue
            groups.append((word_tuple,tuple(WORD_INDEX[x] for x in word_tuple if x in WORD_INDEX)))
        pools.append(groups)
        print(f"{name}: {len(groups)} candidate triples, 0-3 BIP39 per triple",flush=True)
    orders=list(itertools.permutations(range(4))) if args.permute else [(0,1,2,3)]
    jobs=[(order,group) for order in orders for group in pools[order[0]]]
    passed=checked=finished=0
    start=time.monotonic()
    print(f"Starting {len(jobs)} jobs ({len(orders)} orders), {args.workers} workers",flush=True)
    with mp.Pool(args.workers,initializer=init,initargs=(pools,)) as pool:
        for reply in pool.imap_unordered(worker,jobs,chunksize=1):
            checked+=reply["checked"]
            passed+=reply["passed"]
            finished+=1
            if "flag" in reply:
                print("FLAG:",reply["flag"],flush=True)
                print("PHRASE:",reply["mnemonic"],flush=True)
                pool.terminate()
                return
            if finished % max(1,len(jobs)//15)==0:
                print(f"Progress {finished}/{len(jobs)} jobs; {checked:,} tested, {passed:,} pass APK checksum; elapsed {time.monotonic()-start:.1f}s",flush=True)
    print(f"No match: {checked:,} total phrases, {passed:,} APK-checksum passing phrases, elapsed {time.monotonic()-start:.1f}s",flush=True)

if __name__=="__main__":main()
