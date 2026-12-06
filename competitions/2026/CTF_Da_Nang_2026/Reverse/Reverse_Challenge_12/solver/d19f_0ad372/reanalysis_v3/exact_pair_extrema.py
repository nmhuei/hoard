#!/usr/bin/env python3
import numpy as np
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
chars=range(32,127)

def best_for(perm,mode,objective):
    s=['?']*16; diff=float(b2[1]-b2[0]); o0=float(b2[0]); o1=float(b2[1]); act=0; hidden=[]
    for i,hi,lo,wh,wl,bb in rows:
        ui,uj=perm[hi],perm[lo]
        best=None
        for ch in chars:
            for cl in chars:
                xh,xl=modes[mode](np.array([ch,cl],dtype=float))
                h=max(wh*xh+wl*xl+bb,0.0)
                d=float((W2[1,i]-W2[0,i])*h)
                oo0=float(W2[0,i]*h); oo1=float(W2[1,i]*h)
                if objective=='maxdiff': score=d
                elif objective=='mindiff': score=-d
                elif objective=='maxout1': score=oo1
                elif objective=='minout0': score=-oo0
                elif objective=='minabs_hidden': score=-abs(h)
                elif objective=='max_hidden': score=h
                else: score=d
                # tie breaker to produce varied readable chars
                score2=(score, int(chr(ch).isalnum())+int(chr(cl).isalnum()), -abs(ch-80)-abs(cl-80))
                if best is None or score2>best[0]:
                    best=(score2,ch,cl,h,d,oo0,oo1)
        _,ch,cl,h,d,oo0,oo1=best
        s[ui]=chr(ch); s[uj]=chr(cl); diff+=d; o0+=oo0; o1+=oo1; act+=h>1e-7; hidden.append(h)
    return ''.join(s),diff,o0,o1,act,hidden

lines=['perm,mode,maxdiff,mindiff,maxdiff_s,mindiff_s,maxdiff_active,mindiff_active']
details=[]
for pname,perm in perms.items():
    for mname in modes:
        smax,dmax,o0max,o1max,actmax,hmax=best_for(perm,mname,'maxdiff')
        smin,dmin,o0min,o1min,actmin,hmin=best_for(perm,mname,'mindiff')
        lines.append(f'{pname},{mname},{dmax:.6f},{dmin:.6f},{smax!r},{smin!r},{actmax},{actmin}')
        details.append((dmax,pname,mname,smax,o0max,o1max,actmax,hmax))
(Path(ROOT/'reanalysis_v3'/'exact_pair_extrema.csv')).write_text('\n'.join(lines)+'\n')
print('Top maxdiff candidates by simple wrappers')
for d,p,m,s,o0,o1,act,h in sorted(details, reverse=True)[:80]:
    print(f'diff={d:10.6f} perm={p:18s} mode={m:14s} active={act} out=({o0:.6f},{o1:.6f}) s={s!r}')
