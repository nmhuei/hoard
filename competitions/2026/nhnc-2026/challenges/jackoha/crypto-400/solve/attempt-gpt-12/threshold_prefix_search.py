#!/usr/bin/env python3
import json, math, bisect
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['nmc']=r['n']-r['c']
    r['ratio_cn']=r['c']/r['n']; r['ratio_pq']=r['p']/r['q']; r['len_c']=len(str(r['c'])); r['len_n']=len(str(r['n']))
fields=['c','n','p','q','gp','gq','gp2','gq2','sum','diff','rp','rq','nmc','ratio_cn','ratio_pq','len_c','len_n']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields:
    orders['by_'+f]=sorted(range(896), key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
pfxs=[]
for label,w,msb in [('8m',8,1),('8l',8,0),('7m',7,1),('7l',7,0)]:
    bits=[]
    for b in b'NHNC{':
        seq=[(b>>i)&1 for i in (range(w-1,-1,-1) if msb else range(w))]
        bits+=seq
    pfxs.append((label,bits))
hits=[]
for fname in fields:
    vals=[rows[i][fname] for i in range(896)]
    # thresholds: unique midpoints if discrete small, otherwise quantiles plus exact powers/decimal
    cand=[]
    us=sorted(set(vals))
    if len(us)<=2000:
        cand += us # use >= t
    # add quantiles
    for k in range(1,100): cand.append(us[int(k*(len(us)-1)/100)])
    if fname in ['n','c','p','q','sum','diff','nmc']:
        cand += [10**d for d in range(1,21)] + [2**b for b in range(1,65)]
    cand=sorted(set(cand))
    for t in cand:
        base=[1 if v>=t else 0 for v in vals]
        if sum(base) in (0,len(base)): continue
        for oname,idx in orders.items():
            bits=[base[i] for i in idx]
            for inv in [0,1]:
                b2=bits if inv==0 else [x^1 for x in bits]
                for lab,pfx in pfxs:
                    d=sum(b2[j]!=pfx[j] for j in range(len(pfx)))
                    if d==0:
                        hits.append((fname,t,oname,inv,lab,'exact'))
                    elif d<=3:
                        hits.append((fname,t,oname,inv,lab,'d'+str(d)))
print('hits',len(hits))
for h in hits[:200]: print(h)
