#!/usr/bin/env python3
import json, hashlib, itertools, math
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['nmc']=r['n']-r['c']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in ['c','n','p','q','rp','rq','sum','diff','gp','gq','nmc']:
    orders['by_'+f]=sorted(range(896),key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
pfx=[int(ch) for b in b'NHNC{' for ch in f'{b:08b}']
def pack(bits,w=8,lsb=False):
    out=[]
    for i in range(0,len(bits)-w+1,w):
        chunk=bits[i:i+w]
        if lsb: chunk=chunk[::-1]
        v=0
        for z in chunk: v=(v<<1)|z
        out.append(v)
    return bytes(out)
seeds=['','stage1','chal1','NHNC','jackoha','ONsec','crypto','certificate','6767','8000','13412','1337']
reps=[]
for r in rows:
    reps.append({
      'tuple_dec':f"{r['c']},{r['n']}",
      'tuple_list':f"[{r['c']},{r['n']}]",
      'c_dec':str(r['c']), 'n_dec':str(r['n']), 'p_dec':str(r['p']), 'q_dec':str(r['q']),
      'pq_dec':f"{r['p']},{r['q']}", 'all_dec':','.join(str(r[k]) for k in ['i','c','n','p','q']),
      'cn_be':r['c'].to_bytes(8,'big')+r['n'].to_bytes(8,'big'),
      'cn_le':r['c'].to_bytes(8,'little')+r['n'].to_bytes(8,'little'),
      'pq_be':r['p'].to_bytes(4,'big')+r['q'].to_bytes(4,'big'),
      'idx_dec':str(r['i']), 'idx_tuple':f"{r['i']}:{r['c']}:{r['n']}",
    })
features=[]
for repname in reps[0].keys():
  for seed in seeds:
    for alg in ['sha256','sha1','md5','blake2s']:
      dig=[]
      for rr in reps:
        data=rr[repname]
        if isinstance(data,str): data=data.encode()
        data=seed.encode()+data
        h=getattr(hashlib,alg)(data).digest()
        dig.append(h)
      for bit in range(min(64,len(dig[0])*8)):
        features.append((f'{alg}:{seed}:{repname}:bit{bit}', [(d[bit//8]>>(7-bit%8))&1 for d in dig]))
      # low byte direct
      features.append((f'{alg}:{seed}:{repname}:byte0', [d[0] for d in dig]))
print('features',len(features),'orders',len(orders))
hits=[]; near=[]
for name,arr in features:
  isbits=max(arr)<=1
  for on,idx in orders.items():
    seq=[arr[i] for i in idx]
    if isbits:
      for inv in [0,1]:
        bits=[x^inv for x in seq]
        d=sum(bits[i]!=pfx[i] for i in range(40))
        if d<=3: near.append((d,name,on,inv,''.join(map(str,bits[:40]))))
        for w in [7,8]:
          for lsb in [0,1]:
            bs=pack(bits,w,lsb)
            if b'NHNC{' in bs: hits.append(('bit',name,on,inv,w,lsb,bs.find(b'NHNC{'),bs[bs.find(b'NHNC{'):bs.find(b'NHNC{')+80]))
    else:
      for trans in ['raw','xorff','mod95']:
        if trans=='raw': bs=bytes(seq)
        elif trans=='xorff': bs=bytes([x^255 for x in seq])
        else: bs=bytes([32+x%95 for x in seq])
        if b'NHNC{' in bs: hits.append(('byte',name,on,trans,bs.find(b'NHNC{'),bs[bs.find(b'NHNC{'):bs.find(b'NHNC{')+80]))
print('hits',len(hits),'near',len(near))
for h in hits[:50]: print('HIT',h)
for n in sorted(near)[:50]: print('NEAR',n)
