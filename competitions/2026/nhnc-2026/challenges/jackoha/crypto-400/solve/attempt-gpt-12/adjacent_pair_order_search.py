#!/usr/bin/env python3
import json,itertools,math
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
 r['gp']=r['p']-r['prev_p'];r['gq']=r['q']-r['prev_q'];r['gp2']=r['gp']//2;r['gq2']=r['gq']//2
 r['rp']=r['c']%r['p'];r['rq']=r['c']%r['q'];r['sum']=r['p']+r['q'];r['diff']=r['q']-r['p'];r['nmc']=r['n']-r['c'];r['xcn']=r['c']^r['n']
fields=['c','n','p','q','gp','gq','gp2','gq2','rp','rq','sum','diff','nmc','xcn']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields:
 orders['by_'+f]=sorted(range(896),key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
needle=b'NHNC{'
def pack(bits,w,lsb):
 out=[]
 for i in range(0,len(bits)-w+1,w):
  chunk=bits[i:i+w]
  if lsb: chunk=chunk[::-1]
  v=0
  for b in chunk:v=(v<<1)|b
  out.append(v)
 return bytes(out)
hits=[]; best=[]
pfx=[int(ch) for b in needle for ch in f'{b:08b}']
for on,idx in orders.items():
 ordered=[rows[i] for i in idx]
 for f,g in itertools.product(fields,fields):
  valsf=[r[f] for r in ordered]; valsg=[r[g] for r in ordered]
  for off in [0,1]:
   bits=[1 if valsf[i]<valsg[i+1] else 0 for i in range(off,len(ordered)-1,2)]
   for inv in [0,1]:
    bb=[b^inv for b in bits]
    # prefix hamming for first 40 where enough
    if len(bb)>=40:
     d=sum(bb[i]!=pfx[i] for i in range(40));
     if d<=5: best.append((d,on,f,g,off,inv,''.join(map(str,bb[:40]))))
    for w in [7,8]:
     for lsb in [0,1]:
      bs=pack(bb,w,lsb)
      if needle in bs:
       hits.append((on,f,g,off,inv,w,lsb,bs.find(needle),bs[:100]))
print('hits',len(hits),'best',len(best))
for h in hits[:100]: print('HIT',h)
for b in sorted(best)[:100]: print('BEST',b)
