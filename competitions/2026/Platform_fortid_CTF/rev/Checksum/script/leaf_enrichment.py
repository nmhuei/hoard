#!/usr/bin/env python3
"""Permutation test: is the frequency of expected plaintext bytes unusually high
among direct references to one-byte XOR leaf functions?
No secret text is recovered; only test known-plaintext calibrators and known prefix.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
import random
for name,lo,hi,text in [('DOG',0x5ae70,0x5c5a0,b'dog'),('FLAG',0x5c5b0,0x6aa00,b'FortID{}')]:
 vals=Counter(local[c] for a in syms if lo<=a<=hi and calls[a] for c in calls[a] if not calls[c])
 universe=[v for v in range(1,256)]
 targets=set(text)
 score=sum(vals[x] for x in targets)
 exp=len(targets)*sum(vals.values())/255
 rng=random.Random(1981);samples=150000
 sim=[sum(vals[x] for x in rng.sample(universe,len(targets))) for _ in range(samples)]
 p=(1+sum(x>=score for x in sim))/(samples+1)
 print(name,'source',text,'target byte values',len(targets),'observed',score,'expected',round(exp,2),'enrichment',round(score/exp,3),'permutation-p',round(p,5))
 print('  byte counts',[(chr(v),vals[v]) for v in sorted(targets)])
