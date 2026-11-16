#!/usr/bin/env python3
"""Check *all* 24 orders of exact what3words references at native airport points.

Unlike prior searches, this intentionally does not require all 12 input words
to be BIP39: MainActivity.z drops unknown indices before its checksum.
"""
import itertools
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"script"/"whatfreewords-py"))
sys.path.insert(0,str(ROOT/"script"))
sys.path.insert(0,str(ROOT/"solver"))
from whatfreewords import WhatFreeWords
from generate_pools import AIRPORTS
from bip39_filter_bug import apk_checksum
from solve import WORD_INDEX, TARGET, priv_from_mnemonic, eth_address, NONCE, CIPHERTEXT, DOMAIN, AAD
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def attempt(mnemonic, silent=False):
    words = mnemonic.split()
    if not apk_checksum(words): return False
    private=priv_from_mnemonic(mnemonic)
    address=eth_address(private)
    if not silent:print("CHECKSUM PASS: address",address,"mnemonic:",mnemonic,flush=True)
    if address==TARGET:
        flag=AESGCM(hashlib.sha256(private+DOMAIN).digest()).decrypt(NONCE,CIPHERTEXT,AAD).decode()
        print("FLAG FOUND:",flag,flush=True)
        return True
    return False

def main():
    w=WhatFreeWords()
    triples=[tuple(w.latlon2words(*p).split(".")) for _,p in AIRPORTS]
    print("Original native array order:", [name for name,_ in AIRPORTS])
    for (name,_),tri in zip(AIRPORTS,triples):
        print(name,".".join(tri),"BIP39 recognized",sum(word in WORD_INDEX for word in tri))
    checked=0
    valid=0
    for order in itertools.permutations(range(4)):
        phrase=" ".join(word for i in order for word in triples[i])
        checked+=1
        if apk_checksum(phrase.split()):valid+=1
        if attempt(phrase):return
    print("Checked",checked,"exact-airport 12-word phrases,",valid,"passed APK's checksum; no address match.")

if __name__=="__main__":main()
