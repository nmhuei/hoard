#!/usr/bin/env python3
"""Reproduce the flag: plot each clean small chunk's champion positions PER CHUNK.
Small chunks (idx%3==1) are plaintext; pull in-range adjacent int16 (x,z), scatter per
chunk. The hand-drawn letters should appear as dense strokes. SR y grows down -> try flip."""
import os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(__file__); PL=os.path.join(HERE,"plain")
def load(i): return np.frombuffer(open(os.path.join(PL,f"p{i:02d}.bin"),"rb").read(),np.uint8)
def i16(d):
    v=(d[:-1].astype(np.int32))|(d[1:].astype(np.int32)<<8)
    return np.where(v>=32768,v-65536,v)

SMALL=[i for i in range(1,81) if i%3==1]   # 1,4,7,...,79
LO,HI=0,15000
cols=5; rows=(len(SMALL)+cols-1)//cols
fig,axes=plt.subplots(rows,cols,figsize=(3*cols,3*rows),dpi=85)
axes=np.array(axes).reshape(-1)
for k,i in enumerate(SMALL):
    d=load(i); v=i16(d); n=len(v)
    x=v[:n-2]; z=v[2:]
    m=(x>=LO)&(x<=HI)&(z>=LO)&(z<=HI)&((x>80)|(z>80))  # drop zero-pad axis noise
    xs=x[m]; zs=z[m]
    ax=axes[k]
    ax.scatter(xs, HI-zs, s=0.4, alpha=0.25, c='k')   # flip z (image coords)
    ax.set_title(f"p{i:02d} (t~{(SMALL.index(i))*60}s) {m.sum()}",fontsize=7)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
for k in range(len(SMALL),len(axes)): axes[k].axis('off')
plt.tight_layout(); plt.savefig(os.path.join(HERE,"repro_perchunk.png"))
print("saved repro_perchunk.png ; small chunks:",len(SMALL))
