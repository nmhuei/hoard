import json, math, itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['nmc']=r['n']-r['c']
fields=['c','n','p','q','gp','gq','gp2','gq2','sum','diff','rp','rq','nmc']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields:
    orders['by_'+f]=sorted(range(896), key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
# build symbol streams 0..3 from pairs of bits various
streams=[]
for f in fields:
    vals=[r[f] for r in rows]
    for b1 in range(0,min(16,max(vals).bit_length())):
      for b2 in range(b1+1,min(16,max(vals).bit_length())):
        streams.append((f'{f}:bits{b1},{b2}', [((v>>b1)&1)*2+((v>>b2)&1) for v in vals]))
    # mod4, decimal len mod4, popcount mod4
    streams.append((f'{f}:mod4',[v%4 for v in vals]))
    streams.append((f'{f}:pop4',[v.bit_count()%4 for v in vals]))
# pairs p/q bit combine
for fa,fb in itertools.combinations(fields,2):
    va=[r[fa] for r in rows]; vb=[r[fb] for r in rows]
    for b in range(0,8):
        streams.append((f'{fa}.{fb}:bit{b}', [((va[i]>>b)&1)*2+((vb[i]>>b)&1) for i in range(896)]))
# legendre symbols 2 bits
lp=[];lq=[]
for r in rows:
    lp.append(1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0)
    lq.append(1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0)
streams.append(('leg', [lp[i]*2+lq[i] for i in range(896)]))
# p/q mod4 full (1 or 3 => bit)
streams.append(('p2q2',[(((r['p']>>1)&1)<<1)|((r['q']>>1)&1) for r in rows]))
# decode symbols to bit pairs with permutations and order of two bits
prefix=b'NHNC{'
pfx=''.join(f'{b:08b}' for b in prefix)
hits=[]
perms=list(itertools.permutations(range(4)))
for sname,syms in streams:
  for oname,idx in orders.items():
    os=[syms[i] for i in idx]
    for perm in perms:
      mapped=[perm[x] for x in os]
      for bitorder in [0,1]:
        bits=[]
        for x in mapped:
          b=[(x>>1)&1,x&1]
          if bitorder: b=b[::-1]
          bits += b
        # scan exact anywhere byte aligned? any offset 0..15
        bs=''.join(map(str,bits))
        pos=bs.find(pfx)
        if pos!=-1:
          hits.append((sname,oname,perm,bitorder,'pos',pos))
          continue
        d=sum(bits[i]!=int(pfx[i]) for i in range(len(pfx)))
        if d<=4:
          hits.append((sname,oname,perm,bitorder,'d',d,''.join(map(str,bits[:40]))))
print('streams',len(streams),'hits',len(hits))
for h in hits[:100]: print(h)
