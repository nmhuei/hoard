#!/usr/bin/env python3
import json, math, itertools, statistics
rows=json.load(open('../../DATA/stage1_FULL_896_factorizations.json')) if False else json.load(open('DATA/stage1_FULL_896_factorizations.json'))
prefix=b'NHNC{'
pfx8_msb=[(b>>(7-i))&1 for b in prefix for i in range(8)]
pfx8_lsb=[(b>>i)&1 for b in prefix for i in range(8)]
pfx7_msb=[(b>>(6-i))&1 for b in prefix for i in range(7)]
pfx7_lsb=[(b>>i)&1 for b in prefix for i in range(7)]
vals={}
for key in ['c','n','p','q','prev_p','prev_q']:
    vals[key]=[r[key] for r in rows]
# derived numeric fields
vals.update({
 'gp':[r['p']-r['prev_p'] for r in rows],
 'gq':[r['q']-r['prev_q'] for r in rows],
 'gp2':[(r['p']-r['prev_p'])//2 for r in rows],
 'gq2':[(r['q']-r['prev_q'])//2 for r in rows],
 'sum':[r['p']+r['q'] for r in rows],
 'diff':[r['q']-r['p'] for r in rows],
 'phi':[(r['p']-1)*(r['q']-1) for r in rows],
 'lam':[math.lcm(r['p']-1,r['q']-1) for r in rows],
 'cmp_g':[1 if (r['p']-r['prev_p'])>(r['q']-r['prev_q']) else 0 for r in rows],
 'cmp_pqmod4':[1 if (r['p']%4)>(r['q']%4) else 0 for r in rows],
 'cmodp':[r['c']%r['p'] for r in rows],
 'cmodq':[r['c']%r['q'] for r in rows],
 'cdivp':[r['c']//r['p'] for r in rows],
 'cdivq':[r['c']//r['q'] for r in rows],
 'nminus':[r['n']-r['c'] for r in rows],
 'xor_cn':[r['c']^r['n'] for r in rows],
})
orders={
 'file':list(range(len(rows))), 'rev':list(reversed(range(len(rows)))),
}
for name,arr in list(vals.items()):
    if all(isinstance(x,int) for x in arr):
        orders['by_'+name]=sorted(range(len(rows)), key=lambda i:(arr[i],i))
        orders['by_'+name+'_desc']=list(reversed(orders['by_'+name]))
# boolean features
features=[]
# bit positions
for name,arr in vals.items():
    if not all(isinstance(x,int) for x in arr): continue
    maxb=max(abs(x).bit_length() for x in arr)
    for b in range(min(maxb,64)):
        bits=[(x>>b)&1 for x in arr]
        features.append((f'{name}:bit{b}',bits))
    # modulo parity of decimal digit sums? popcount bits?
    features.append((f'{name}:poppar',[x.bit_count()&1 for x in arr]))
    features.append((f'{name}:digitpar',[sum(map(int,str(abs(x))))&1 for x in arr]))
    for m in [3,5,7,11,13,17,19,31,37,67,95,127,257,256,255,16,8,4]:
        features.append((f'{name}:mod{m}_hi',[1 if x % m >= m//2 else 0 for x in arr]))
        # equal residues for small maybe too many; use residues 0..m-1 for small
        if m<=17:
            for r in range(m):
                features.append((f'{name}:mod{m}_eq{r}',[1 if x%m==r else 0 for x in arr]))
# comparisons among fields
keys=list(vals.keys())
for a,b in itertools.combinations(keys,2):
    aa=vals[a]; bb=vals[b]
    if len(aa)==len(bb) and all(isinstance(x,int) for x in aa+bb):
        features.append((f'{a}>{b}',[1 if aa[i]>bb[i] else 0 for i in range(len(rows))]))
        features.append((f'{a}%{b}_par' if False else f'{a}+{b}:par',[((aa[i]+bb[i])&1) for i in range(len(rows))]))
# legendre states
lp=[]; lq=[]
for r in rows:
    lp.append(1 if pow(r['c']%r['p'],(r['p']-1)//2,r['p'])==1 else 0)
    lq.append(1 if pow(r['c']%r['q'],(r['q']-1)//2,r['q'])==1 else 0)
features += [('legp',lp),('legq',lq),('legxor',[a^b for a,b in zip(lp,lq)]),('legand',[a&b for a,b in zip(lp,lq)])]
print('features',len(features),'orders',len(orders))

def ham(bits,pfx): return sum(bits[i]!=pfx[i] for i in range(len(pfx)))
res=[]
for fname,basebits in features:
    # skip all same
    if sum(basebits) in (0,len(basebits)): continue
    for oname,idxs in orders.items():
        bits=[basebits[i] for i in idxs]
        for inv in [0,1]:
            bb=bits if not inv else [x^1 for x in bits]
            for pfxname,pfx,width in [('8m',pfx8_msb,8),('8l',pfx8_lsb,8),('7m',pfx7_msb,7),('7l',pfx7_lsb,7)]:
                d=ham(bb,pfx)
                if d<=5:
                    res.append((d,fname,oname,inv,pfxname,''.join(map(str,bb[:len(pfx)]))))
res.sort()
print('matches <=5',len(res))
for r in res[:200]: print(r)
