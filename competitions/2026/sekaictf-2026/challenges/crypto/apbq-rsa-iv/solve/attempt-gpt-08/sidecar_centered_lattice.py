#!/usr/bin/env python3
"""Sidecar exact-kernel hidden-divisor probe for apbq-rsa-iv.

This is deliberately different from the raw projective-line/Coppersmith probes.
Take two exact integer relations r,s with r·h=s·h=0.  Then for the
hidden coefficient vectors a,b:

    r·a and s·a are multiples of q,    r·b and s·b are multiples of p.

Because reduced exact relations have ~824-bit entries, the hidden quotients are
only about 424 bits (824+624-1024), much smaller than the raw 1248-bit pair
cross-products.  This script tries a centered two-linear hidden-divisor lattice
on these sidecar equations, and reports whether any reduced row crosses the
Howgrave-Graham p^m threshold or yields a direct gcd.
"""
from __future__ import annotations
from collections import defaultdict, Counter
from fractions import Fraction
from pathlib import Path
import ast, itertools, math, os, re, subprocess, sys, time

ROOT = Path(__file__).resolve().parents[2]
HANDOUT = ROOT / 'handout' / 'crypto_apbq-rsa-iv' / 'apbq-rsa-iv.py'

def parse_instance():
    text = HANDOUT.read_text(); comment = text.split("'''",1)[1]
    n = int(re.search(r"n = (\d+)", comment).group(1))
    c = int(re.search(r"c = (\d+)", comment).group(1))
    h = ast.literal_eval(re.search(r"hints = (\[.*?\])", comment, re.S).group(1))
    return n,c,h

def dot(a,b): return sum(int(x)*int(y) for x,y in zip(a,b))

def lll_2d(rows):
    # exact 2-row LLL sufficient for the relation lattice basis
    b=[list(map(int,r)) for r in rows]
    changed=True
    while changed:
        changed=False
        if dot(b[1],b[1]) < dot(b[0],b[0]):
            b[0],b[1]=b[1],b[0]; changed=True
        mu=Fraction(dot(b[1],b[0]), dot(b[0],b[0]))
        q=(2*mu.numerator + (1 if mu.numerator>=0 else -1)*mu.denominator)//(2*mu.denominator)
        # safer nearest
        q=round(float(mu)) if abs(mu.numerator.bit_length()-mu.denominator.bit_length())<50 else int(mu.numerator//mu.denominator)
        # exact nearest recompute
        n,d=mu.numerator,mu.denominator
        if n>=0: q=(2*n+d)//(2*d)
        else: q=-((-2*n+d)//(2*d))
        if q:
            b[1]=[b[1][i]-q*b[0][i] for i in range(3)]; changed=True
            continue
        lhs=dot(b[1],b[1])
        # Lovasz delta=3/4 in 2D
        if Fraction(lhs,1) < (Fraction(3,4)-mu*mu)*dot(b[0],b[0]):
            b[0],b[1]=b[1],b[0]; changed=True
    return b

def egcd(a,b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g,x1,y1 = egcd(b, a % b)
    return (g, y1, x1 - (a//b)*y1)

def exact_h_kernel(h):
    # Primitive Z-basis for {x in Z^3 : h.x = 0}.
    # If g=gcd(h0,h1) and u*h0+v*h1=g, then
    #   (h1/g,-h0/g,0), (u*h2,v*h2,-g)
    # spans the full integer kernel (not just a high-index sublattice).
    g,u,v = egcd(h[0], h[1])
    rows=[[h[1]//g, -h[0]//g, 0], [u*h[2], v*h[2], -g]]
    return lll_2d(rows)

def clean(p): return {e:c for e,c in p.items() if c}
def add(a,b,scale=1):
    r=dict(a)
    for e,c in b.items():
        r[e]=r.get(e,0)+scale*c
        if r[e]==0: del r[e]
    return r
def mul(a,b):
    r=defaultdict(int)
    for ea,ca in a.items():
        for eb,cb in b.items():
            r[(ea[0]+eb[0],ea[1]+eb[1],ea[2]+eb[2])] += ca*cb
    return clean(r)
def powp(p,k):
    r={(0,0,0):1}
    for _ in range(k): r=mul(r,p)
    return r
def mons_deg(d):
    out=[]
    for s in range(d+1):
        for e0 in range(s+1):
            for e1 in range(s-e0+1):
                out.append((e0,e1,s-e0-e1))
    return out
def sf(e,X):
    z=1
    for ee,xx in zip(e,X): z *= xx**ee
    return z
def rowbits(r):
    return (sum(int(x)*int(x) for x in r).bit_length()/2) if any(r) else -999

def rank_select(rows, mod=2305843009213693951):
    order=sorted(range(len(rows)), key=lambda i: max((abs(x).bit_length() for x in rows[i] if x), default=0))
    piv=[]; chosen=[]
    for idx in order:
        v=[x%mod for x in rows[idx]]
        for pc,prow in piv:
            if v[pc]:
                fac=v[pc]; v=[(v[j]-fac*prow[j])%mod for j in range(len(v))]
        pc=next((j for j,a in enumerate(v) if a),None)
        if pc is None: continue
        inv=pow(v[pc],-1,mod); v=[a*inv%mod for a in v]
        new=[]
        for opc,prow in piv:
            if prow[pc]:
                fac=prow[pc]; prow=[(prow[j]-fac*v[j])%mod for j in range(len(v))]
            new.append((opc,prow))
        new.append((pc,v)); new.sort(); piv=new; chosen.append(rows[idx])
        if len(chosen)==len(rows[0]): break
    return chosen

def build_lattice(rel0, rel1, m=2, t=3, window_bits=623):
    n,c,h=parse_instance()
    B=1<<624
    C=B//2
    W=1<<window_bits
    X=[W,W,W]
    # variables are y_i, x_i = C + y_i.  Centering removes the zero vector component.
    f1={(1,0,0):rel0[0], (0,1,0):rel0[1], (0,0,1):rel0[2], (0,0,0):C*sum(rel0)}
    f2={(1,0,0):rel1[0], (0,1,0):rel1[1], (0,0,1):rel1[2], (0,0,0):C*sum(rel1)}
    f1=clean(f1); f2=clean(f2)
    polys=[]; labels=[]
    for i in range(m+1):
        for j in range(m+1-i):
            base=mul(powp(f1,i), powp(f2,j))
            if m-i-j:
                base={e:c0*(n**(m-i-j)) for e,c0 in base.items()}
            d=max((sum(e) for e in base), default=0)
            for mon in mons_deg(t-d):
                polys.append(mul(base,{mon:1})); labels.append((i,j,mon))
    monlist=mons_deg(t)
    rows=[[p.get(e,0)*sf(e,X) for e in monlist] for p in polys]
    return n,h,C,X,monlist,rows,labels

def unscale(row, mons, X):
    p={}
    for coeff,e in zip(row,mons):
        if coeff:
            den=sf(e,X)
            if coeff % den: return None
            p[e]=coeff//den
    return clean(p)

def reduce_rows(rows, timeout=240, delta='0.99'):
    basis=rank_select(rows)
    print(f'raw rows={len(rows)} cols={len(rows[0])} selected={len(basis)}')
    print('selected maxbits=', max(abs(x).bit_length() for r in basis for x in r if x))
    exe=Path(__file__).with_name('lll_ld')
    if not exe.exists():
        raise FileNotFoundError('lll_ld missing; copy/compile it first')
    inp=f'{len(basis)} {len(basis[0])}\n'+'\n'.join(' '.join(map(str,r)) for r in basis)+'\n'
    st=time.time()
    proc=subprocess.run([str(exe), delta, '250000', '1'], input=inp, text=True, capture_output=True, timeout=timeout)
    print('lll wall=', round(time.time()-st,2))
    if proc.stderr: print(proc.stderr[-1200:])
    lines=proc.stdout.strip().splitlines()
    red=[[int(x) for x in line.split()] for line in lines[1:]] if lines else []
    red.sort(key=rowbits)
    return red

def eval_poly(p, y):
    total=0
    for e,c in p.items():
        v=c
        for i,ee in enumerate(e):
            if ee: v *= y[i]**ee
        total += v
    return total

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--m',type=int,default=2)
    ap.add_argument('--t',type=int,default=3)
    ap.add_argument('--window-bits',type=int,default=623)
    ap.add_argument('--timeout',type=int,default=240)
    ap.add_argument('--delta',default='0.99')
    args=ap.parse_args()
    n,c,h=parse_instance(); rels=exact_h_kernel(h)
    print('n bits',n.bit_length(),'h bits',[x.bit_length() for x in h])
    print('exact h-kernel relation bitlengths:')
    for r in rels:
        print([abs(x).bit_length() for x in r], 'dot_h=', dot(r,h))
    # A sidecar quotient for hidden a/b would be about relbits+624-1024 ~= 424 bits.
    print('expected hidden sidecar quotient bits about', max(abs(x).bit_length() for r in rels for x in r)+624-1024)
    n,h,C,X,mons,rows,labels=build_lattice(rels[0],rels[1],args.m,args.t,args.window_bits)
    red=reduce_rows(rows,args.timeout,args.delta)
    print('first reduced rowbits', [round(rowbits(r),1) for r in red[:12]])
    outs=[]
    for idx,row in enumerate(red):
        p=unscale(row,mons,X)
        if p is None or not p: continue
        sb=max((abs(c)*sf(e,X)).bit_length() for e,c in p.items())
        outs.append((sb,idx,max(sum(e) for e in p),len(p),max(abs(c).bit_length() for c in p.values()),p))
    outs.sort(key=lambda x:x[:5])
    print('HG threshold bits beta*m ~=', args.m*n.bit_length()/2, 'usable polys', len(outs))
    for o in outs[:20]:
        print('poly', o[:5], 'degree counts', dict(Counter(sum(e) for e in o[5])))
        if o[2] <= 2 and o[3] <= 10:
            print(o[5])
    # direct gcd sanity on reduced linear rows if any appear
    for o in outs[:50]:
        if o[2] == 1:
            # no root known; evaluating at center only catches accidental factors
            val=eval_poly(o[5], (0,0,0))
            g=math.gcd(abs(val), n)
            if 1<g<n:
                print('FACTOR_FROM_CENTER',g)
                return
    print('no factor from sidecar centered lattice')

if __name__ == '__main__':
    main()
