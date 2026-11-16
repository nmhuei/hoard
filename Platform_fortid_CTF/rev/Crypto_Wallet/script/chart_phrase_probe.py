#!/usr/bin/env python3
"""Check whether chart's twelve hard-coded floats encode wallet phrase indices.

Only simple reproducible deterministic transformations, with no writeups.
Always verify resulting Ethereum address and optionally AES-GCM tag.
"""
import struct,itertools,hashlib,math,sys,time
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/"solver"))
from solve import WORDS,WORD_INDEX,TARGET,entropy_to_mnemonic,priv_from_mnemonic,eth_address,valid_mnemonic,recover

scores=(34,29,42,38,57,51,64,60,75,70,84,93)
bases=[float(x)/100 for x in scores]
seen=set()
mnemonics=[]
def push(words,label):
    words=tuple(words)
    if len(words)!=12 or words in seen:return
    seen.add(words)
    if valid_mnemonic(words):mnemonics.append((words,label))

for factor in (1,2,4,8,10,11,16,20,22,32,33,40,50,64,100,101,128,256,511,512,1024,2047,2048,4096):
    for offset in (0,1,-1,12,42,1337,2026):
        for method in (int,round,math.ceil):
            for invert in (False,True):
                inds=[]
                for x in bases:
                    v=method((1-x if invert else x)*factor)+offset
                    inds.append(v%2048)
                push([WORDS[i] for i in inds],f"chart_value factor={factor} offset={offset} {method.__name__} invert={invert}")
                push([WORDS[i] for i in inds[::-1]],f"reversed chart_value factor={factor} offset={offset} {method.__name__} invert={invert}")

# Derive standard entropy by hashing text representations of the values.
formats=[
    ",".join(str(v) for v in bases),
    " ".join(f"{v:.2f}" for v in bases),
    "".join(f"{v:.2f}" for v in bases),
    "".join(f"{n:02d}" for n in scores),
    "-".join(map(str,scores)),
    "".join(map(str,scores)),
    bytes(scores),
    b"".join(struct.pack("<f",x) for x in bases),
    b"".join(struct.pack("<d",x) for x in bases),
    b"".join(struct.pack(">f",x) for x in bases),
    b"".join(struct.pack(">d",x) for x in bases),
]
for f in formats:
    payload=f.encode() if isinstance(f,str) else f
    for candidate in (payload,payload[::-1]):
        variants=[
            hashlib.md5(candidate).digest(),
            hashlib.sha256(candidate).digest()[:16],
            hashlib.sha256(candidate).digest()[-16:],
            hashlib.sha512(candidate).digest()[:16],
            hashlib.sha3_256(candidate).digest()[:16],
            candidate[:16].ljust(16,b'\0'),
        ]
        for ent in variants:
            push(entropy_to_mnemonic(ent),"hash or bytes from chart")

print("Checked",len(seen),"distinct mnemonic sequences from chart data;",len(mnemonics),"passed BIP39 checksum",flush=True)
for words,label in mnemonics:
    phrase=" ".join(words)
    if eth_address(priv_from_mnemonic(phrase))==TARGET:
        print("FOUND",label,phrase,flush=True)
        recover(phrase,True)
        break
else:
    print("No target address for",len(mnemonics),"checksum-valid chart-derived candidates",flush=True)
