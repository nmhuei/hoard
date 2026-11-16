#!/usr/bin/env python3
"""Check EVM development mnemonic patterns under the APK's checksum bug.

Tries 11 repetitions of test + every word in the offline whatfreewords
dictionary, plus 2048 BIP39 stems and a short list of thematic suffixes.
"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"solver"))
sys.path.insert(0,str(HERE/"whatfreewords-py"))
from solve import WORDS,WORD_INDEX,TARGET,apk_checksum,priv_from_mnemonic,eth_address
from whatfreewords import WhatFreeWords

ENDINGS=("junk","fortid","fortidctf","wallet","crypto","cryptowallet","recovery","recover","secret","password","seed","lost","access","airport","travel","flag","challenge","winner","bitcoin","ethereum","private","apple","cat","about","hello","world","future","fortidwallet","test")

def worker(first_last):
    stem,last=first_last
    phrase=(stem+" ")*11+last
    if apk_checksum(phrase.split()) and eth_address(priv_from_mnemonic(phrase))==TARGET:
        return phrase
    return None

def main():
    data=WhatFreeWords()
    jobs=[("test",w) for w in data.num2word if w.isascii() and w.isalpha() and w not in WORD_INDEX]
    jobs.extend((first,last) for first in WORDS for last in ENDINGS if last not in WORD_INDEX)
    jobs=list(dict.fromkeys(jobs))
    print(len(jobs),"candidate dev phrases",flush=True)
    start=time.monotonic()
    with mp.Pool(min(8,os.cpu_count() or 2)) as pool:
        for idx,hit in enumerate(pool.imap_unordered(worker,jobs,chunksize=200),1):
            if hit:
                print("ADDRESS MATCH:",hit,flush=True)
                pool.terminate()
                return
            if idx%12000==0:
                print(idx,"tested",round(time.monotonic()-start,1),"s",flush=True)
    print("No matches",len(jobs),"checked",round(time.monotonic()-start,1),"s",flush=True)

if __name__=="__main__":main()
