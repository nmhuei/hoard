#!/usr/bin/env python3
# Satoshi's Revenge (boroCTF) — decode the Brainfuck hidden as dark-on-black
# rendered text in @soulfullybinded's post image (pbs.twimg media HJgOODRWQAMJYoB).
# tesseract mangles BF; this does deterministic monospace glyph-grid classification.
from PIL import Image
import numpy as np, sys
im = Image.open(sys.argv[1] if len(sys.argv)>1 else 'post_brainfuck.png').convert('L')
mask = (np.array(im)>15).astype(np.uint8)
rows = mask.sum(axis=1)>0
bands=[]; s=None
for i,v in enumerate(rows):
    if v and s is None: s=i
    elif not v and s is not None: bands.append((s,i)); s=None
if s is not None: bands.append((s,len(rows)))
def classify(band,c0,c1):
    g=band[:,c0:c1]; ys,xs=np.where(g)
    if len(ys)==0: return ''
    top,bot=ys.min(),ys.max(); left,right=xs.min(),xs.max()
    h=bot-top+1; Hb=g.shape[0]; sub=(g[top:bot+1,left:right+1]>0); sh,sw=sub.shape
    cy=(top+bot)/2/Hb
    if h<=0.40*Hb: return '-' if cy<0.60 else '.'
    cc=sw//2; cr=sh//2
    ccol=sub[:,max(0,cc-1):cc+2].sum(axis=1).astype(bool).sum()>=0.7*sh
    crow=sub[max(0,cr-1):cr+2,:].sum(axis=0).astype(bool).sum()>=0.6*sw
    if ccol and crow: return '+'
    colspan=sub.sum(axis=0)
    if colspan.max()>=0.8*sh: return '[' if int(np.argmax(colspan))<sw/2 else ']'
    nl=ys[xs<=left+1]; nr=ys[xs>=right-1]
    vl=np.var(nl) if len(nl)>1 else 0; vr=np.var(nr) if len(nr)>1 else 0
    return '<' if vl<vr else '>'
out=[]
for (r0,r1) in bands:
    band=mask[r0:r1,:]; cols=band.sum(axis=0)>0; cs=None; gs=[]
    for i,v in enumerate(cols):
        if v and cs is None: cs=i
        elif not v and cs is not None: gs.append((cs,i)); cs=None
    if cs is not None: gs.append((cs,len(cols)))
    for (c0,c1) in gs: out.append(classify(band,c0,c1))
bf=''.join(out)
def run(code):
    code=[c for c in code if c in '+-<>[].,']; t=[0]*30000;p=i=0;r=[];jt={};st=[]
    for k,c in enumerate(code):
        if c=='[':st.append(k)
        elif c==']' and st:j=st.pop();jt[j]=k;jt[k]=j
    n=0
    while i<len(code) and n<5_000_000:
        n+=1;c=code[i]
        if c=='+':t[p]=(t[p]+1)%256
        elif c=='-':t[p]=(t[p]-1)%256
        elif c=='>':p+=1
        elif c=='<':p-=1
        elif c=='.':r.append(t[p])
        elif c=='[' and t[p]==0:i=jt.get(i,i)
        elif c==']' and t[p]!=0:i=jt.get(i,i)
        i+=1
    return bytes(r)
print(run(bf).decode('latin1'))
