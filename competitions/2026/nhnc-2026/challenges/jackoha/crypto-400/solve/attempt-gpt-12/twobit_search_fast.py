import json, math, itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['nmc']=r['n']-r['c']
fields=['c','n','p','q','gp','gq','gp2','gq2','sum','diff','rp','rq','nmc']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields[:]:
    orders['by_'+f]=sorted(range(896), key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
streams=[]
for f in fields:
    vals=[r[f] for r in rows]
    mb=min(12,max(vals).bit_length())
    for b1 in range(mb):
      for b2 in range(b1+1,mb):
        streams.append((f'{f}:bits{b1},{b2}', [(((v>>b1)&1)<<1)|((v>>b2)&1) for v in vals]))
    streams.append((f'{f}:mod4',[v%4 for v in vals]))
    streams.append((f'{f}:pop4',[v.bit_count()%4 for v in vals]))
# common pair bit combine but only p/q, rp/rq, gp/gq, c/n maybe
for fa,fb in [('p','q'),('gp','gq'),('gp2','gq2'),('rp','rq'),('c','n'),('cdivp','cdivq')]:
    if fa not in rows[0] or fb not in rows[0]: continue
    va=[r[fa] for r in rows]; vb=[r[fb] for r in rows]
    for b in range(12): streams.append((f'{fa}.{fb}:bit{b}', [(((va[i]>>b)&1)<<1)|((vb[i]>>b)&1) for i in range(896)]))
lp=[];lq=[]
for r in rows:
    lp.append(1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0)
    lq.append(1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0)
streams.append(('leg', [(lp[i]<<1)|lq[i] for i in range(896)]))
streams.append(('p2q2',[(((r['p']>>1)&1)<<1)|((r['q']>>1)&1) for r in rows]))
# prefix bits length 40
pfx_bits=[int(ch) for b in b'NHNC{' for ch in f'{b:08b}']
pfx_str=''.join(map(str,pfx_bits))
perms=list(itertools.permutations(range(4)))
# precompute two bit lists for mapped symbol value and order
mapbits={}
for perm in perms:
    for bo in [0,1]:
        tb=[]
        for s in range(4):
            x=perm[s]
            bits=[(x>>1)&1,x&1]
            if bo: bits=bits[::-1]
            tb.append(bits)
        mapbits[(perm,bo)]=tb
hits=[]
for si,(sname,syms) in enumerate(streams):
  if si%200==0: print('stream',si,'/',len(streams), flush=True)
  for oname,idx in orders.items():
    first20=[syms[i] for i in idx[:20]]
    # for exact anywhere, build only if start near? after exact start no? We'll scan start + first 256 bits for prefix
    first128=[syms[i] for i in idx[:128]]
    for perm in perms:
      for bo in [0,1]:
        tb=mapbits[(perm,bo)]
        bits=[]
        for x in first20: bits.extend(tb[x])
        d=sum(bits[j]!=pfx_bits[j] for j in range(40))
        if d<=3:
            hits.append(('start',d,sname,oname,perm,bo,''.join(map(str,bits[:40]))))
        # exact scan in first 256 bits
        bstr=''.join(''.join(map(str,tb[x])) for x in first128)
        pos=bstr.find(pfx_str)
        if pos!=-1:
            hits.append(('scan',pos,sname,oname,perm,bo))
print('streams',len(streams),'hits',len(hits))
for h in hits[:200]: print(h)
