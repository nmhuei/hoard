#!/usr/bin/env python3
"""Stage-1 hash-derived row predicate prefix search.
Tests whether a simple hash bit of row text/bytes, optionally under common row orders,
starts as the NHNC{ bitstream. This covers constructions where the visible random
row is keyed/filtered by a digest predicate rather than by direct numeric bitplanes.
"""
import json, hashlib
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['nmc']=r['n']-r['c']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in ['c','n','p','q','rp','rq','sum','diff','gp','gq','nmc']:
    orders['by_'+f]=sorted(range(896),key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
pfx=[int(ch) for b in b'NHNC{' for ch in f'{b:08b}']
seeds=['','stage1','chal1','NHNC','jackoha','ONsec','crypto','certificate','6767']
def rep(r,name):
    if name=='tuple_dec': return f"{r['c']},{r['n']}".encode()
    if name=='tuple_list': return f"[{r['c']},{r['n']}]".encode()
    if name=='c_dec': return str(r['c']).encode()
    if name=='n_dec': return str(r['n']).encode()
    if name=='pq_dec': return f"{r['p']},{r['q']}".encode()
    if name=='cn_be': return r['c'].to_bytes(8,'big')+r['n'].to_bytes(8,'big')
    if name=='pq_be': return r['p'].to_bytes(4,'big')+r['q'].to_bytes(4,'big')
    if name=='idx_tuple': return f"{r['i']}:{r['c']}:{r['n']}".encode()
    raise KeyError(name)
reps=['tuple_dec','tuple_list','c_dec','n_dec','pq_dec','cn_be','pq_be','idx_tuple']
algs=['sha256','sha1','md5','blake2s']
near=[]; tested=0
for repname in reps:
  rowdata=[rep(r,repname) for r in rows]
  for seed in seeds:
    s=seed.encode()
    for alg in algs:
      dig=[getattr(hashlib,alg)(s+d).digest() for d in rowdata]
      nb=min(64,len(dig[0])*8)
      for bit in range(nb):
        arr=[(d[bit//8]>>(7-bit%8))&1 for d in dig]
        for on,idx in orders.items():
          seq=[arr[i] for i in idx[:40]]
          d=sum(seq[i]!=pfx[i] for i in range(40))
          d2=40-d
          best=min(d,d2)
          if best<=3:
            near.append((best,repname,seed,alg,bit,on,1 if d2<d else 0,''.join(map(str,seq))))
        tested+=1
print('tested_feature_bits', tested)
print('orders', len(orders), 'near_le_3', len(near))
for x in sorted(near)[:100]:
    print('NEAR', x)
