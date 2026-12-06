#!/usr/bin/env python3
import json,math,itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
 r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['phi']=(r['p']-1)*(r['q']-1); r['lam']=math.lcm(r['p']-1,r['q']-1)
fields=['p','q','sum','diff','gp','gq','i']

def crt_pair(a,m,b,n):
 t=((b-a)%n)*pow(m,-1,n)%n
 return a+m*t,m*n

def scan(label,x,M):
 for valname,val in [('x',x),('M-x',(M-x)%M)]:
  bs=val.to_bytes((val.bit_length()+7)//8 or 1,'big')
  for en,b in [('be',bs),('le',bs[::-1])]:
   pos=b.find(b'NHNC{')
   if pos!=-1: print('HIT',label,valname,en,pos,b[pos:pos+100])
# model c = a*S + b mod n, b from field or zero/index
bfields=['zero','i','p','q','sum','diff','gp','gq']
for af in fields:
 for bf in bfields:
  x=0;M=1;ok=0;bad=0
  for r in rows:
   a=r['i']+1 if af=='i' else r[af]
   b=0 if bf=='zero' else (r['i'] if bf=='i' else r[bf])
   n=r['n']
   if math.gcd(a,n)!=1: bad+=1; continue
   res=((r['c']-b)*pow(a,-1,n))%n
   x,M=crt_pair(x,M,res,n); ok+=1
  if ok>800: scan(f'a={af},b={bf}',x,M)
print('done')
