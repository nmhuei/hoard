#!/usr/bin/env python3
import json, math, itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['nmc']=r['n']-r['c']; r['phi']=(r['p']-1)*(r['q']-1); r['lam']=math.lcm(r['p']-1,r['q']-1)
fields=['c','n','p','q','gp','gq','gp2','gq2','sum','diff','rp','rq','nmc','phi','lam']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields:
    orders['by_'+f]=sorted(range(896), key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
streams=[]
for f in fields:
    vals=[r[f] for r in rows]
    mb=min(16,max(vals).bit_length())
    for b1 in range(mb):
      for b2 in range(b1+1,mb):
        streams.append((f'{f}:bits{b1},{b2}', [(((v>>b1)&1)<<1)|((v>>b2)&1) for v in vals]))
    streams.append((f'{f}:mod4',[v%4 for v in vals]))
    streams.append((f'{f}:pop4',[v.bit_count()%4 for v in vals]))
for fa,fb in itertools.combinations(['p','q','gp','gq','gp2','gq2','rp','rq','c','n','phi','lam'],2):
    va=[r[fa] for r in rows]; vb=[r[fb] for r in rows]
    for b in range(8):
        streams.append((f'{fa}.{fb}:bit{b}', [(((va[i]>>b)&1)<<1)|((vb[i]>>b)&1) for i in range(896)]))
# legendre state
lp=[];lq=[]
for r in rows:
    lp.append(1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0)
    lq.append(1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0)
streams.append(('leg', [(lp[i]<<1)|lq[i] for i in range(896)]))
# mapping tables: for each perm/bo build byte per 4 symbols? 4 symbols*2 bits = 8 bits
maps=[]
for perm in itertools.permutations(range(4)):
  for bo in [0,1]:
    bitpairs=[]
    for s in range(4):
      x=perm[s]
      pair=[(x>>1)&1,x&1]
      if bo: pair=pair[::-1]
      bitpairs.append(pair)
    # table for chunk of 4 symbols to byte
    table={}
    for chunk in itertools.product(range(4), repeat=4):
      v=0
      for s in chunk:
        for bit in bitpairs[s]: v=(v<<1)|bit
      table[chunk]=v
    maps.append((perm,bo,table,bitpairs))
print('streams',len(streams),'orders',len(orders),'maps',len(maps))
needle=b'NHNC{'
hits=[]
for si,(sname,syms) in enumerate(streams):
  if si%500==0: print('si',si, flush=True)
  for oname,idx in orders.items():
    os=[syms[i] for i in idx]
    # offsets in symbols 0..3 for byte alignment
    for perm,bo,table,bitpairs in maps:
      for off in range(4):
        out=[]
        upto=len(os)-((len(os)-off)%4)
        for j in range(off,upto,4):
          out.append(table[(os[j],os[j+1],os[j+2],os[j+3])])
        bs=bytes(out)
        pos=bs.find(needle)
        if pos!=-1:
          hits.append((sname,oname,perm,bo,off,pos,bs[pos:pos+80]))
          print('HIT',hits[-1], flush=True)
print('hits',len(hits))
for h in hits[:100]: print(h)
