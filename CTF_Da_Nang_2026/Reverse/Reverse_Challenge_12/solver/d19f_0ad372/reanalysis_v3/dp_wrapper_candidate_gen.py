#!/usr/bin/env python3
import numpy as np, itertools, heapq
from pathlib import Path
ROOT=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372')
D=np.load(ROOT/'model_arrays_d19f_0ad372.npz')
W1=next(D[k] for k in D.files if D[k].shape==(8,16)); b1=next(D[k] for k in D.files if D[k].shape==(8,))
W2=next(D[k] for k in D.files if D[k].shape==(2,8)); b2=next(D[k] for k in D.files if D[k].shape==(2,))
rows=[]
for i,row in enumerate(W1):
    nz=np.where(np.abs(row)>1e-7)[0].tolist(); a,b=nz
    if abs(row[a])>=abs(row[b]): hi,lo=a,b
    else: hi,lo=b,a
    rows.append((i,hi,lo,float(row[hi]),float(row[lo]),float(b1[i])))
pair_hilo=[]; pair_lohi=[]
for _,hi,lo,_,_,_ in rows:
    pair_hilo += [hi,lo]; pair_lohi += [lo,hi]
perms={'id':list(range(16)),'rev':list(reversed(range(16))),'pair_hilo_fill':pair_hilo,'pair_lohi_fill':pair_lohi}
for name,perm in list(perms.items()):
    inv=[0]*16
    for si,mp in enumerate(perm): inv[mp]=si
    perms['inv_'+name]=inv
modes={
 'raw':lambda a:a,
 'div255':lambda a:a/255.0,
 'div127':lambda a:a/127.0,
 'printable01':lambda a:(a-32.0)/94.0,
 'center255':lambda a:a/127.5-1.0,
 'neg_center255':lambda a:1.0-a/127.5,
 'minus95':lambda a:a-95.0,
 'neg_minus95':lambda a:95.0-a,
 'minus64':lambda a:a-64.0,
 'neg_minus64':lambda a:64.0-a,
}
false_set={'A'*16,' '*16,'~'*16,'0'*16,'RJaxxxxx9xAOOxx+','CG<00000O0LEE00W','ealxxxxxYx\\ccxxQ','FLAG{3ba30d527d}','flag{3ba30d527d}'}
chars=list(range(32,127))

def eval_s(s,perm,mode):
    vals=np.array([ord(c) for c in s],dtype=float)
    x=modes[mode](vals[np.array(perm)]).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0).ravel(); o=(h@W2.T+b2).ravel()
    return h,o

def build_options(perm,mode,row):
    i,hi,lo,wh,wl,bb=row
    ui=perm[hi]; uj=perm[lo]
    opts=[]
    for ch in chars:
      for cl in chars:
        arr=np.array([ch,cl],dtype=float)
        xh,xl=modes[mode](arr)
        h=max(wh*xh+wl*xl+bb,0.0)
        o0=float(W2[0,i]*h); o1=float(W2[1,i]*h); diff=o1-o0
        opts.append((diff,o0,o1,h,ui,ch,uj,cl))
    return opts

def assemble(selected):
    s=['?']*16
    for diff,o0,o1,h,ui,ch,uj,cl in selected:
        if s[ui] not in ['?', chr(ch)]: return None
        if s[uj] not in ['?', chr(cl)]: return None
        s[ui]=chr(ch); s[uj]=chr(cl)
    if any(c=='?' for c in s): return None
    return ''.join(s)

def top_products(per_row, keyidx, reverse=True, topn=200, take=8):
    # keep per-row top alternatives, combine by product; enough because only 8 rows
    small=[]
    for opts in per_row:
        small.append(sorted(opts,key=lambda x:x[keyidx], reverse=reverse)[:take])
    out=[]
    for combo in itertools.product(*small):
        s=assemble(combo)
        if not s or s in false_set: continue
        diff=float(b2[1]-b2[0]+sum(x[0] for x in combo))
        o0=float(b2[0]+sum(x[1] for x in combo)); o1=float(b2[1]+sum(x[2] for x in combo))
        act=sum(1 for x in combo if x[3]>1e-7)
        score=diff if keyidx==0 and reverse else (-diff if keyidx==0 else (o1 if keyidx==2 else -o0))
        out.append((score,s,diff,o0,o1,act))
    out.sort(reverse=True)
    seen=set(); uniq=[]
    for item in out:
        if item[1] in seen: continue
        seen.add(item[1]); uniq.append(item)
        if len(uniq)>=topn: break
    return uniq

allc=[]
for pname,perm in perms.items():
  for mname in modes:
    per_row=[build_options(perm,mname,row) for row in rows]
    jobs=[('maxdiff',0,True),('mindiff',0,False),('maxout1',2,True),('minout0',1,False)]
    for label,key,revv in jobs:
        for score,s,diff,o0,o1,act in top_products(per_row,key,revv,topn=20,take=5):
            # local labels only; server truth unknown
            allc.append((pname,mname,label,score,s,diff,o0,o1,act))
    # zero hidden row choices
    zrows=[]; ok=True
    for opts in per_row:
        zs=[x for x in opts if x[3]<=1e-7]
        if not zs:
            ok=False; break
        # choose syntactically diverse zero options
        zrows.append(zs[:12])
    if ok:
        count=0
        for combo in itertools.product(*zrows):
            s=assemble(combo)
            if not s or s in false_set: continue
            diff=float(b2[1]-b2[0]); o0=float(b2[0]); o1=float(b2[1])
            allc.append((pname,mname,'zero_hidden',diff,s,diff,o0,o1,0))
            count+=1
            if count>=20: break
# rank: prefer strings that look nontrivial and have extreme local signal
def ascii_bonus(s):
    return sum(c.isalnum() or c in '{}_-@!#$%^&*+=:;,.?/\\' for c in s)
ranked=sorted(allc,key=lambda x:(ascii_bonus(x[4]), abs(x[5]), -x[8]), reverse=True)
seen=set(); out=[]
for item in ranked:
    if item[4] in seen: continue
    seen.add(item[4]); out.append(item)
    if len(out)>=300: break
print('generated_unique',len(seen),'showing',len(out))
print('perm,mode,label,diff,active,out0,out1,string')
for p,m,label,score,s,diff,o0,o1,act in out:
    print(f'{p},{m},{label},{diff:.6f},{act},{o0:.6f},{o1:.6f},{s!r}')
(Path(ROOT/'reanalysis_v3'/'dp_candidates_top300.txt')).write_text('\n'.join(f'{p},{m},{label},{diff:.6f},{act},{o0:.6f},{o1:.6f},{s!r}' for p,m,label,score,s,diff,o0,o1,act in out))
