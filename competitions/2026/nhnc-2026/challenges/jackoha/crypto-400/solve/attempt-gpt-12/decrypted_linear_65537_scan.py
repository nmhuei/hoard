#!/usr/bin/env python3
"""Check common-e RSA with simple known linear padding after private decryption.
Model: c_i = (a_i*S + b_i)^65537 mod n_i.  Since every row is invertible for
e=65537, decrypt each row and CRT-combine (m_i-b_i)/a_i mod n_i for common
small field choices of a_i,b_i.
"""
import json, math
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']
    r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['one']=1; r['zero']=0; r['idx']=r['i']; r['idx1']=r['i']+1
fields=['one','idx1','idx','p','q','sum','diff','gp','gq','rp','rq']
bfields=['zero','idx','idx1','p','q','sum','diff','gp','gq','rp','rq']
def crt_pair(a,m,b,n):
    t=((b-a)%n)*pow(m,-1,n)%n
    return a+m*t,m*n
def find_flag(x,M):
    for val in [x,(M-x)%M]:
        bs=val.to_bytes((val.bit_length()+7)//8 or 1,'big')
        for name,b in [('be',bs),('le',bs[::-1])]:
            pos=b.find(b'NHNC{')
            if pos>=0:
                return name,pos,b[pos:pos+120]
    return None
E=65537
ms=[]
for r in rows:
    phi=(r['p']-1)*(r['q']-1)
    ms.append(pow(r['c'],pow(E,-1,phi),r['n']))
hits=[]; tested=0
for af in fields:
    for bf in bfields:
        x=0; M=1; ok=0
        for m,r in zip(ms,rows):
            a=r[af]; b=r[bf]; n=r['n']
            if math.gcd(a,n)!=1:
                continue
            res=((m-b)*pow(a,-1,n))%n
            x,M=crt_pair(x,M,res,n); ok+=1
        tested += 1
        got=find_flag(x,M)
        if got:
            hits.append((af,bf,ok,got))
print('tested_linear_models', tested)
print('hits', len(hits))
for h in hits:
    print('HIT', h)
