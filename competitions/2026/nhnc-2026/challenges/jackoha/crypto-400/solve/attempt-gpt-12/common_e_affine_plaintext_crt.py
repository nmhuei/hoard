#!/usr/bin/env python3
import json, math, re
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
exps=[3,5,17,257,65537,31337,6767,67,1337]
adjusts=[]
for typ in ['sub_i','add_i','sub_i2','add_i2','xor_i','xor_i2','sub_c_low','sub_n_low','sub_p_low','sub_q_low']:
    adjusts.append(typ)

def crt_pair(a,m,b,n):
    t=((b-a)%n)*pow(m,-1,n)%n
    return a+m*t,m*n

def scan_int(label,x,M):
    reps=[('x',x),('M-x',(M-x)%M)]
    for rname,val in reps:
        bs=val.to_bytes((val.bit_length()+7)//8 or 1,'big')
        for name,b in [('be',bs),('le',bs[::-1])]:
            pos=b.find(b'NHNC{')
            if pos>=0: print('HIT',label,rname,name,pos,b[pos:pos+120])
for e in exps:
    ms=[]; mods=[]; idx=[]
    for i,r in enumerate(rows):
        phi=(r['p']-1)*(r['q']-1)
        if math.gcd(e,phi)!=1: continue
        d=pow(e,-1,phi); ms.append(pow(r['c'],d,r['n'])); mods.append(r['n']); idx.append(i)
    if len(ms)<200: continue
    for typ in adjusts:
        x=0;M=1; ok=True
        for m,n,i in zip(ms,mods,idx):
            r=rows[i]
            if typ=='sub_i': res=(m-i)%n
            elif typ=='add_i': res=(m+i)%n
            elif typ=='sub_i2': res=(m-i*i)%n
            elif typ=='add_i2': res=(m+i*i)%n
            elif typ=='xor_i': res=(m^i)%n
            elif typ=='xor_i2': res=(m^(i*i))%n
            elif typ=='sub_c_low': res=(m-(r['c']&0xffffffffffffffff))%n
            elif typ=='sub_n_low': res=(m-(r['n']&0xffffffffffffffff))%n
            elif typ=='sub_p_low': res=(m-r['p'])%n
            elif typ=='sub_q_low': res=(m-r['q'])%n
            try: x,M=crt_pair(x,M,res,n)
            except ValueError: ok=False; break
        if ok: scan_int(f'e={e}:{typ}:rows={len(ms)}',x,M)
print('done')
