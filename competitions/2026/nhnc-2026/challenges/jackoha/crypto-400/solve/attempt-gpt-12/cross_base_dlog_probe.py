#!/usr/bin/env python3
import json, math, sympy as sp, re
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
records=[]
for idx,r in enumerate(rows):
    p,q,c=r['p'],r['q'],r['c']
    rp=c%p; rq=c%q
    rec={'i':idx}
    try:
        rec['log_q_mod_p']=sp.discrete_log(p,rp,q%p)
    except Exception:
        rec['log_q_mod_p']=None
    try:
        rec['log_p_mod_q']=sp.discrete_log(q,rq,p%q)
    except Exception:
        rec['log_p_mod_q']=None
    # variants +/-: c mod p maybe ±q^e
    try:
        rec['log_negq_mod_p']=sp.discrete_log(p,rp,(-q)%p)
    except Exception: rec['log_negq_mod_p']=None
    try:
        rec['log_negp_mod_q']=sp.discrete_log(q,rq,(-p)%q)
    except Exception: rec['log_negp_mod_q']=None
    records.append(rec)
print('computed')
for key in ['log_q_mod_p','log_p_mod_q','log_negq_mod_p','log_negp_mod_q']:
    vals=[rec[key] for rec in records]
    print(key,'defined',sum(v is not None for v in vals),'small<256',sum(v is not None and v<256 for v in vals),'max',max(v for v in vals if v is not None))
# scan streams with placeholders 0
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in ['c','n','p','q']:
    orders['by_'+f]=sorted(range(896),key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))

def scan(name,arr):
    for oname,idx in orders.items():
        seq=[arr[i] if arr[i] is not None else 0 for i in idx]
        for trans in ['low8','low7','mod95']:
            if trans=='low8': bs=bytes([x&255 for x in seq])
            elif trans=='low7': bs=bytes([x&127 for x in seq])
            else: bs=bytes([32+(x%95) for x in seq])
            if b'NHNC{' in bs or b'flag' in bs.lower(): print('hit',name,oname,trans,bs.find(b'NHNC'),bs[:100])
        for b in range(32):
            bits=[(x>>b)&1 for x in seq]
            for inv in [0,1]:
                bb=[z^inv for z in bits]
                for w in [7,8]:
                    for lsb in [0,1]:
                        out=[]
                        for i in range(0,len(bb)-w+1,w):
                            ch=bb[i:i+w]
                            if lsb: ch=ch[::-1]
                            val=0
                            for z in ch: val=(val<<1)|z
                            out.append(val)
                        bs=bytes(out)
                        if b'NHNC{' in bs: print('bithit',name,oname,b,inv,w,lsb,bs.find(b'NHNC{'),bs[:100])
for key in ['log_q_mod_p','log_p_mod_q','log_negq_mod_p','log_negp_mod_q']:
    scan(key,[rec[key] for rec in records])
