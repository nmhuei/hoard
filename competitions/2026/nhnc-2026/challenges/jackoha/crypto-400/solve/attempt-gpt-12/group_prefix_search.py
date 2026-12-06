#!/usr/bin/env python3
import json, math, itertools, statistics, functools, operator, re
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
# numeric field funcs
for r in rows:
    r['gp']=r['p']-r['prev_p']; r['gq']=r['q']-r['prev_q']; r['gp2']=r['gp']//2; r['gq2']=r['gq']//2
    r['sum']=r['p']+r['q']; r['diff']=r['q']-r['p']; r['phi']=(r['p']-1)*(r['q']-1); r['lam']=math.lcm(r['p']-1,r['q']-1)
    r['rp']=r['c']%r['p']; r['rq']=r['c']%r['q']; r['cdivp']=r['c']//r['p']; r['cdivq']=r['c']//r['q']; r['nmc']=r['n']-r['c']
fields=['c','n','p','q','prev_p','prev_q','gp','gq','gp2','gq2','sum','diff','phi','lam','rp','rq','cdivp','cdivq','nmc']
orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
for f in fields:
    orders['by_'+f]=sorted(range(896), key=lambda i:(rows[i][f],i))
    orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
# add block local? no
prefix=b'NHNC{'

def printable(bs): return all((32<=b<127) for b in bs)
def score(bs):
    return sum(b==prefix[i] for i,b in enumerate(bs[:len(prefix)]))

def agg_values(vals):
    # vals list len group
    out={}
    s=sum(vals); x=0
    for v in vals: x^=v & ((1<<64)-1)
    sv=sorted(vals)
    out['sum']=s; out['xor']=x; out['min']=sv[0]; out['max']=sv[-1]; out['range']=sv[-1]-sv[0]; out['median']=sv[len(sv)//2]
    out['first']=vals[0]; out['last']=vals[-1]; out['first_last_diff']=vals[-1]-vals[0]; out['first_last_xor']=(vals[-1]^vals[0])
    # comparison masks adjacent and sorted ranks for <=8
    mask=0
    for j in range(len(vals)-1): mask=(mask<<1)|(1 if vals[j]<vals[j+1] else 0)
    out['adj_lt_mask']=mask
    # rank pattern Lehmer to int (size small)
    rank=0; fact=1
    # Lehmer code for order of vals stable
    perm=sorted(range(len(vals)), key=lambda j:(vals[j],j))
    # inverse? compute lehmer of perm
    avail=list(range(len(vals))); leh=0
    for j,p in enumerate(perm):
        k=avail.index(p); leh = leh*(len(vals)-j)+k; avail.pop(k)
    out['lehmer_sortidx']=leh
    # count parity/threshold
    mean=s/len(vals)
    out['above_mean_mask']=sum((1<<j) if vals[j]>mean else 0 for j in range(len(vals)))
    return out
hits=[]
for group in [7,8,14,16]:
    ngrp=896//group
    if ngrp < len(prefix): continue
    for oname,idxs in orders.items():
        ordered=[rows[i] for i in idxs]
        for f in fields:
            arr=[r[f] for r in ordered]
            # values per group for each aggregate
            agg_names=None; streams={}
            for gi in range(ngrp):
                vals=arr[gi*group:(gi+1)*group]
                ag=agg_values(vals)
                if agg_names is None:
                    agg_names=list(ag.keys()); streams={k:[] for k in agg_names}
                for k,v in ag.items(): streams[k].append(v)
            for aname,st in streams.items():
                # byte transforms
                transforms=[]
                transforms.append(('low8',[x&255 for x in st]))
                transforms.append(('hi8',[(x>>max(0,x.bit_length()-8))&255 if x else 0 for x in st]))
                transforms.append(('mod95',[32+(x%95) for x in st]))
                transforms.append(('low7',[x&127 for x in st]))
                transforms.append(('divg_low8',[(x//group)&255 for x in st]))
                # deltas of st
                ds=[(st[i+1]-st[i]) for i in range(len(st)-1)]
                if len(ds)>=len(prefix):
                    transforms.append(('delta_low8',[x&255 for x in ds]))
                    transforms.append(('delta_abs_low8',[abs(x)&255 for x in ds]))
                    transforms.append(('delta_mod95',[32+(x%95) for x in ds]))
                for tname,bs in transforms:
                    for invmode in ['raw','xorff']:
                        b2=bs if invmode=='raw' else [b^255 for b in bs]
                        if b2[:len(prefix)]==list(prefix) or b'NHNC{' in bytes(b2):
                            hits.append(('exact',group,oname,f,aname,tname,invmode,bytes(b2[:80])))
                        sc=sum((b2[i]==prefix[i]) for i in range(min(len(prefix),len(b2))))
                        if sc>=4 and len(b2)>=len(prefix):
                            hits.append((f'score{sc}',group,oname,f,aname,tname,invmode,bytes(b2[:80])))
print('hits',len(hits))
for h in hits[:200]: print(h)
