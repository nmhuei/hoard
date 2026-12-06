#!/usr/bin/env python3
import json, math, itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['nmc']=r['n']-r['c']
    r['ratio']=r['c']/r['n']
fields=['c','n','p','q','gp','gq','gp2','gq2','sum','diff','rp','rq','nmc','ratio']
# bit features small set
features=[]
for f in fields:
    vals=[r[f] for r in rows]
    if isinstance(vals[0],float):
        features += [(f+'>.5',[int(v>.5) for v in vals])]
        continue
    mb=min(16,max(vals).bit_length())
    for b in range(mb): features.append((f':bit{b}',[(int(v)>>b)&1 for v in vals]))
    features.append((f':poppar',[int(v).bit_count()&1 for v in vals]))
    features.append((f':mod3hi',[1 if int(v)%3 else 0 for v in vals]))
# legendre
lp=[];lq=[]
for r in rows:
 lp.append(1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0); lq.append(1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0)
features += [('legp',lp),('legq',lq),('legxor',[a^b for a,b in zip(lp,lq)])]
prefix=b'NHNC{'
pfx7=[(b>>(6-i))&1 for b in prefix for i in range(7)]
pfx8=[(b>>(7-i))&1 for b in prefix for i in range(8)]
hits=[]
# global block partitions offset 0..block-1? try consecutive blocks after offset, ignore prefix starts at offset maybe
for block,pfx in [(7,pfx7),(8,pfx8)]:
  for sortf in ['none']+fields:
    for desc in [0,1]:
      if sortf=='none' and desc: continue
      order=[]
      for start in range(0,896,block):
        inds=list(range(start,min(start+block,896)))
        if len(inds)<block: continue
        if sortf!='none': inds=sorted(inds,key=lambda i:(rows[i][sortf],i), reverse=bool(desc))
        order.extend(inds)
      for fname,bits0 in features:
        bits=[bits0[i] for i in order]
        for inv in [0,1]:
          b=[x^inv for x in bits]
          d=sum(b[i]!=pfx[i] for i in range(len(pfx)))
          if d==0:
            # decode preview
            chars=[]
            for st in range(0,len(b)-block+1,block):
              val=0
              for x in b[st:st+block]: val=(val<<1)|x
              chars.append(chr(val) if 32<=val<127 else '.')
            hits.append(('exact',block,sortf,desc,fname,inv,''.join(chars[:80])))
          elif d<=3:
            hits.append(('near'+str(d),block,sortf,desc,fname,inv,''.join(map(str,b[:len(pfx)]))))
print('features',len(features),'hits',len(hits))
for h in hits[:200]: print(h)
