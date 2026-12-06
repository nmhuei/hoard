#!/usr/bin/env python3
import json,math,itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
 r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['one']=1; r['zero']=0; r['idx']=r['i']; r['idx1']=r['i']+1
fields=['one','idx1','idx','p','q','sum','diff','gp','gq','rp','rq']
bfields=['zero','idx','idx1','p','q','sum','diff','gp','gq','rp','rq']
exps=[3,5,7,11,13,17,19,23,29,31,37,41,43,67,257,607,1337,6767,31337,65537,65539,65521]
def crt_pair(a,m,b,n):
 g=math.gcd(m,n)
 if (b-a)%g: raise ValueError
 m1=m//g;n1=n//g
 t=((b-a)//g*pow(m1,-1,n1))%n1
 return (a+m*t)%(m*n1),m*n1
def scan(label,x,M):
 for valname,val in [('x',x),('M-x',(M-x)%M)]:
  bs=val.to_bytes((val.bit_length()+7)//8 or 1,'big')
  for en,b in [('be',bs),('le',bs[::-1])]:
   pos=b.find(b'NHNC{')
   if pos!=-1: print('HIT',label,valname,en,pos,b[pos:pos+120])
# quick exact prefix check to reduce output
for e in exps:
 ms=[]; idx=[]
 for i,r in enumerate(rows):
  phi=(r['p']-1)*(r['q']-1)
  if math.gcd(e,phi)!=1: continue
  ms.append(pow(r['c'],pow(e,-1,phi),r['n'])); idx.append(i)
 if len(ms)<200: continue
 print('e',e,'rows',len(ms), flush=True)
 for af in fields:
  for bf in bfields:
   x=0;M=1;ok=0
   try:
    for m,i in zip(ms,idx):
     r=rows[i]; a=r[af]; b=r[bf]; n=r['n']
     if math.gcd(a,n)!=1: continue
     res=((m-b)*pow(a,-1,n))%n
     x,M=crt_pair(x,M,res,n); ok+=1
    if ok>150: scan(f'e={e},a={af},b={bf},rows={ok}',x,M)
   except Exception:
    pass
print('done')
