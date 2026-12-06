#!/usr/bin/env python3
import itertools, math
from pathlib import Path
import numpy as np

npz='model_arrays_d19f_0ad372.npz' if Path('model_arrays_d19f_0ad372.npz').exists() else 'model_arrays.npz'
D=np.load(npz)
b1=D['t2']; W1=D['t3']
rows=[]
for i,row in enumerate(W1):
    nz=np.nonzero(np.abs(row)>1e-8)[0]
    vals=row[nz]
    order=np.argsort(-np.abs(vals))
    hi=int(nz[order[0]]); lo=int(nz[order[1]])
    wh=float(row[hi]); wl=float(row[lo])
    rows.append((i,hi,lo,wh,wl,float(b1[i])))
print('model arrays:', npz)
print('rows: i, high_pos, low_pos, wh, wl, bias, ratio')
for r in rows: print((*r, r[3]/r[4]))

Ks=[0,16,31,32,47,48,63,64,79,80,94,95,96,100,110,120,126,127,127.5,128]
Ss=[1,2,4,8,16,32,47,63.5,64,94,95,100,127,127.5,128,255,256,512]

def build(K,S,sign,rounder):
    chars=['?']*16; err=0.0; printable=0; alnum=0; bad=0
    pairs=[]
    for i,hi,lo,wh,wl,b in rows:
        target = K + K/256.0 - b*S/(sign*wh)
        if rounder=='floor': H=math.floor(target)
        elif rounder=='ceil': H=math.ceil(target)
        else: H=round(target)
        L=round((target-H)*256)
        while L<0: H-=1; L+=256
        while L>255: H+=1; L-=256
        e=abs((H+L/256.0)-target); err+=e
        pairs.append((i,target,H,L,hi,lo))
        for pos,c in [(hi,H),(lo,L)]:
            if 32<=c<=126:
                chars[pos]=chr(c); printable+=1
                if 48<=c<=57 or 65<=c<=90 or 97<=c<=122: alnum+=1
            else:
                chars[pos]='?'; bad+=1
    s=''.join(chars)
    # prefer fully printable, alnum-ish, low error, not too many same filler chars
    diversity=len(set(s.replace('?','')))
    score=printable*100+alnum*4+diversity-err*1000-bad*200
    return score,err,s,pairs

cands=[]; seen=set()
for K,S,sign,rounder in itertools.product(Ks,Ss,[1,-1],['floor','ceil','round']):
    score,err,s,pairs=build(K,S,sign,rounder)
    if len(s)==16 and all(32<=ord(c)<=126 for c in s) and s not in seen:
        seen.add(s); cands.append((score,err,K,S,sign,rounder,s,pairs))
cands.sort(reverse=True)
out=Path('tools/no_install_dumps/threshold_candidates_d19f.txt')
out.write_text('\n'.join(f'score={score:.3f} err={err:.6g} K={K} S={S} sign={sign} {rounder} s={s!r}' for score,err,K,S,sign,rounder,s,_ in cands)+'\n')
print('generated',len(cands),'->',out)
print('top 60:')
for line in out.read_text().splitlines()[:60]: print(line)
