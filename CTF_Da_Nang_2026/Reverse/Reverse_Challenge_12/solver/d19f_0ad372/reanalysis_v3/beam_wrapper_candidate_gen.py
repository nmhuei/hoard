#!/usr/bin/env python3
import numpy as np, heapq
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
# printable preference: emphasize flag-like/challenge-like printable; but still include all ASCII
chars=list(range(32,127))

def opt_pairs(perm, mode, row, objective, top=24):
    i,hi,lo,wh,wl,bb=row
    ui,uj=perm[hi],perm[lo]
    opts=[]
    for ch in chars:
      for cl in chars:
        xh,xl=modes[mode](np.array([ch,cl],dtype=float))
        h=max(wh*xh+wl*xl+bb,0.0)
        o0=float(W2[0,i]*h); o1=float(W2[1,i]*h); diff=o1-o0
        if objective=='maxdiff': score=diff
        elif objective=='mindiff': score=-diff
        elif objective=='maxout1': score=o1
        elif objective=='minout0': score=-o0
        elif objective=='zero_hidden': score=-abs(h)
        else: score=diff
        # printable/flag-like bonus minor
        bonus=(chr(ch).isalnum()+chr(cl).isalnum())*1e-6
        opts.append((score+bonus,diff,o0,o1,h,ui,ch,uj,cl))
    opts.sort(reverse=True)
    return opts[:top]

def add_pair(state,opt):
    s, diff, o0, o1, act, score = state
    sc,dd,oo0,oo1,h,ui,ch,uj,cl=opt
    lst=list(s)
    if lst[ui] not in ('?', chr(ch)): return None
    if lst[uj] not in ('?', chr(cl)): return None
    lst[ui]=chr(ch); lst[uj]=chr(cl)
    return (''.join(lst), diff+dd, o0+oo0, o1+oo1, act+(1 if h>1e-7 else 0), score+sc)

def beam_search(perm, mode, objective, width=800, opttop=32):
    beam=[('?'*16, float(b2[1]-b2[0]), float(b2[0]), float(b2[1]), 0, 0.0)]
    for row in rows:
        opts=opt_pairs(perm,mode,row,objective,opttop)
        nb=[]
        for st in beam:
            for op in opts:
                ns=add_pair(st,op)
                if ns: nb.append(ns)
        # dedupe by partial string, keep max score
        best={}
        for st in nb:
            k=st[0]
            if k not in best or st[-1]>best[k][-1]: best[k]=st
        beam=sorted(best.values(), key=lambda x:x[-1], reverse=True)[:width]
    out=[]; seen=set()
    for s,diff,o0,o1,act,score in beam:
        if '?' in s or s in false_set or s in seen: continue
        seen.add(s); out.append((score,s,diff,o0,o1,act))
    return out

def local_eval(s,perm,mode):
    vals=np.array([ord(c) for c in s], dtype=float)
    x=modes[mode](vals[np.array(perm)]).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0).ravel(); o=(h@W2.T+b2).ravel()
    return h,o

allc=[]
for pname,perm in perms.items():
  for mname in modes:
    for obj in ['maxdiff','mindiff','maxout1','minout0','zero_hidden']:
        for score,s,diff,o0,o1,act in beam_search(perm,mname,obj):
            # reject hypotheses that already accept known-false under same objective-style simple conditions? Keep all but annotate.
            allc.append((pname,mname,obj,score,s,diff,o0,o1,act))

def string_score(s):
    # prefer mixed printable, not all repeated; flag-like chars; avoid huge runs
    uniq=len(set(s)); alnum=sum(c.isalnum() for c in s); punct=sum(c in '{}_-!@#$%^&*+=:;,.?/\\' for c in s)
    maxrun=1; cur=1
    for a,b in zip(s,s[1:]):
        cur=cur+1 if a==b else 1; maxrun=max(maxrun,cur)
    return uniq*2 + alnum + punct - maxrun*2
ranked=sorted(allc, key=lambda x:(string_score(x[4]), abs(x[5]), -x[8]), reverse=True)
seen=set(); out=[]
for item in ranked:
    if item[4] in seen: continue
    seen.add(item[4]); out.append(item)
    if len(out)>=300: break
lines=['perm,mode,objective,diff,active,out0,out1,string']
for p,m,obj,score,s,diff,o0,o1,act in out:
    lines.append(f'{p},{m},{obj},{diff:.6f},{act},{o0:.6f},{o1:.6f},{s!r}')
(ROOT/'reanalysis_v3'/'beam_candidates_top300.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:80]))
