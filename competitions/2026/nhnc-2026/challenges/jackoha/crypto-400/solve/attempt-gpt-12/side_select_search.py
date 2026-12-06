import json, math, itertools
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
# side bit features p/q parallel
side=[]
for expr in ['val','prev','gap','gap2','mod4b','mod8b1','mod8b2','pop','primepi_approx']:
    bp=[];bq=[]
    for r in rows:
        gp=r['p']-r['prev_p']; gq=r['q']-r['prev_q']
        if expr=='val': vp=r['p']; vq=r['q']
        elif expr=='prev': vp=r['prev_p']; vq=r['prev_q']
        elif expr=='gap': vp=gp; vq=gq
        elif expr=='gap2': vp=gp//2; vq=gq//2
        elif expr=='mod4b': vp=(r['p']>>1); vq=(r['q']>>1)
        elif expr=='mod8b1': vp=(r['p']>>1); vq=(r['q']>>1)
        elif expr=='mod8b2': vp=(r['p']>>2); vq=(r['q']>>2)
        elif expr=='pop': vp=r['p'].bit_count(); vq=r['q'].bit_count()
        elif expr=='primepi_approx':
            vp=int(r['p']/(math.log(r['p'])-1)); vq=int(r['q']/(math.log(r['q'])-1))
        # add bit positions outside loop? no
        bp.append(vp); bq.append(vq)
    maxb=min(16,max(max(bp),max(bq)).bit_length())
    for b in range(maxb):
        side.append((expr+f':bit{b}', [(x>>b)&1 for x in bp], [(x>>b)&1 for x in bq]))
# selectors
sels=[]
for name,arr in {
 'c>n2':[int(r['c']*2>r['n']) for r in rows],
 'cbit0':[r['c']&1 for r in rows],
 'cbit1':[(r['c']>>1)&1 for r in rows],
 'legp':[1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0 for r in rows],
 'legq':[1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0 for r in rows],
 'rp>rq':[int((r['c']%r['p'])>(r['c']%r['q'])) for r in rows],
 'gp>gq':[int((r['p']-r['prev_p'])>(r['q']-r['prev_q'])) for r in rows],
 'pmod4>qmod4':[int((r['p']%4)>(r['q']%4)) for r in rows],
}.items(): sels.append((name,arr))
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for key in ['c','n','p','q']:
    orders['by_'+key]=sorted(range(896), key=lambda i:(rows[i][key],i)); orders['by_'+key+'_desc']=list(reversed(orders['by_'+key]))
pfxs=[]
for lab,w,msb in [('8m',8,1),('8l',8,0),('7m',7,1),('7l',7,0)]:
    bits=[]
    for ch in b'NHNC{':
        rng=range(w-1,-1,-1) if msb else range(w)
        bits += [(ch>>i)&1 for i in rng]
    pfxs.append((lab,bits))
hits=[]
# direct choose, xor, equality side features
for sname,sel in sels:
 for fname,bp,bq in side:
  base=[bq[i] if sel[i] else bp[i] for i in range(896)]
  alt=[bp[i] if sel[i] else bq[i] for i in range(896)]
  combos=[('choose',base),('choose_inv',alt),('xor',[bp[i]^bq[i] for i in range(896)]),('eq',[1^(bp[i]^bq[i]) for i in range(896)])]
  for cname,bits0 in combos:
   for oname,idx in orders.items():
    bits=[bits0[i] for i in idx]
    for inv in [0,1]:
     b=[x^inv for x in bits]
     for lab,pfx in pfxs:
      d=sum(b[i]!=pfx[i] for i in range(len(pfx)))
      if d==0:
       hits.append((sname,fname,cname,oname,inv,lab))
      elif d<=3:
       hits.append(('near'+str(d),sname,fname,cname,oname,inv,lab))
print('side features',len(side),'hits',len(hits))
for h in hits[:100]:print(h)
