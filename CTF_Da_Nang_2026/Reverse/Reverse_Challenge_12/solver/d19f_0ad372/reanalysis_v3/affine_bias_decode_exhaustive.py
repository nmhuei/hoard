import numpy as np
from pathlib import Path
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
W1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,16))
b1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,))
rows=[]
for i,row in enumerate(W1):
    nz=np.where(abs(row)>1e-7)[0].tolist(); a,b=nz
    if abs(row[a])>=abs(row[b]): hi,lo=a,b; wh=abs(row[a])
    else: hi,lo=b,a; wh=abs(row[b])
    rows.append((i,hi,lo,float(b1[i]/wh)))
U=np.array([r[3] for r in rows],float)
print('rows',rows)
chars=np.arange(32,127)
H,L=np.meshgrid(chars,chars,indexing='ij')
P=(H + L/256.0).ravel()
HP=H.ravel().astype(np.int16); LP=L.ravel().astype(np.int16)
# For nearest search by value, P sorted already due mesh order but ensure
idx=np.argsort(P); Ps=P[idx]; HPs=HP[idx]; LPs=LP[idx]

def nearest_err(vals):
    # vals shape (...)
    pos=np.searchsorted(Ps, vals)
    pos=np.clip(pos,1,len(Ps)-1)
    left=pos-1; right=pos
    dl=np.abs(vals-Ps[left]); dr=np.abs(vals-Ps[right])
    take=np.where(dl<=dr,left,right)
    return np.abs(vals-Ps[take]), HPs[take], LPs[take]

def render(hs,ls):
    s=['?']*16
    for (i,hi,lo,u),Hc,Lc in zip(rows,hs,ls):
        s[hi]=chr(int(Hc)); s[lo]=chr(int(Lc))
    return ''.join(s)

def score_string(s):
    score=0
    score += sum(c.isalnum() for c in s)
    score += 5*all(c in '0123456789abcdefABCDEF' for c in s)
    score += 4*('_' in s or '-' in s or '{' in s or '}' in s)
    score -= max(0, len(s)-len(set(s)))
    # penalize too many same filler chars
    for c in set(s):
        if s.count(c)>=5: score -= 5
    return score

candidates=[]
# Exhaustive over anchor rows 0 and 1 only; then repeat a few other anchors with random subsampling if needed.
anchor_pairs=[(0,1),(0,2),(1,2),(0,7),(3,4),(5,6)]
for a,b in anchor_pairs:
    ua,ub=U[a],U[b]
    if abs(ub-ua)<1e-9: continue
    # chunk over P[a], full over P[b]
    top=[]
    for start in range(0,len(P),128):
        Pa=P[start:start+128][:,None]
        Pb=P[None,:]
        S=(Pb-Pa)/(ub-ua)
        C=Pa-S*ua
        # prune ridiculous scales; empirical earlier scales in hundreds/thousands but keep broad
        mask=(np.abs(S)<5000) & (np.abs(C)<1000)
        if not mask.any(): continue
        total=np.zeros_like(S,dtype=float)
        hs=[]; ls=[]
        okmask=mask.copy()
        for r in range(8):
            vals=C+S*U[r]
            err,h,l=nearest_err(vals)
            total += err
            if r==0: pass
            # prune row values outside printable vicinity
            okmask &= (vals>=31.5) & (vals<=126.5)
        # get top few in this chunk
        arr=np.where(okmask,total,np.inf)
        flat=np.argpartition(arr.ravel(), min(40,arr.size-1))[:40]
        for fi in flat:
            e=float(arr.ravel()[fi])
            if not np.isfinite(e): continue
            ii,jj=np.unravel_index(fi,arr.shape)
            c=float(C[ii,jj]); s=float(S[ii,jj])
            vals=c+s*U
            err,hh,ll=nearest_err(vals)
            ss=render(hh,ll)
            top.append((float(err.sum()), -score_string(ss), a,b,s,c,ss,hh,ll,vals,err))
    top.sort(key=lambda x:(x[0],x[1]))
    seen=set(); kept=[]
    for t in top:
        if t[6] in seen: continue
        seen.add(t[6]); kept.append(t)
        if len(kept)>=50: break
    candidates.extend(kept)

candidates.sort(key=lambda x:(x[0],x[1]))
seen=set(); out=[]
for t in candidates:
    if t[6] in seen: continue
    seen.add(t[6]); out.append(t)
    if len(out)>=200: break
lines=[]
for e,negsc,a,b,S,C,s,hh,ll,vals,errs in out:
    lines.append(f'err={e:.8g} score={-negsc:3d} anchor={a},{b} S={S:.9g} C={C:.9g} s={s!r} pairs={[(chr(int(x))+chr(int(y))) for x,y in zip(hh,ll)]}')
Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/affine_bias_decode_exhaustive_top.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:80]))
