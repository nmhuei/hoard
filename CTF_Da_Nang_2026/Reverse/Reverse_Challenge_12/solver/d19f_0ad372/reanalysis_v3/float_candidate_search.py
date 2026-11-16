import numpy as np, math, itertools, re
from pathlib import Path
D=np.load('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/model_arrays_d19f_0ad372.npz', allow_pickle=True)
# identify arrays by shape
arrs=[]
for k in D.files:
    a=D[k]
    if hasattr(a,'shape') and a.dtype.kind in 'fc' and a.size:
        arrs.append((k,a.astype(float)))
print('arrays', [(k,a.shape) for k,a in arrs])
byshape={a.shape:(k,a) for k,a in arrs}
# robust shape pick
b2=[a for k,a in arrs if a.shape==(2,)][0]
b1=[a for k,a in arrs if a.shape==(8,)][0]
W1=[a for k,a in arrs if a.shape==(8,16)][0]
W2=[a for k,a in arrs if a.shape==(2,8)][0]
# row order data
rows=[]
for i,row in enumerate(W1):
    nz=np.where(abs(row)>1e-9)[0]
    a,b=nz
    if abs(row[a])>=abs(row[b]): hi,lo=int(a),int(b); wh=float(row[a]); wl=float(row[b])
    else: hi,lo=int(b),int(a); wh=float(row[b]); wl=float(row[a])
    rows.append((i,hi,lo,wh,wl,float(b1[i])))

seqs={
 'b2_b1': list(b2)+list(b1),
 'b1_b2': list(b1)+list(b2),
 'b1_only': list(b1),
 'b2_b1_W2pos': list(b2)+list(b1)+list(W2[0]),
 'b2_b1_W2neg': list(b2)+list(b1)+list(W2[1]),
 'b2_b1_W2all': list(b2)+list(b1)+list(W2.flatten()),
 'b2_b1_W1large_row': list(b2)+list(b1)+[r[3] for r in rows],
 'b2_b1_W1small_row': list(b2)+list(b1)+[r[4] for r in rows],
 'b2_b1_ratios': list(b2)+list(b1)+[r[5]/r[3] for r in rows]+[r[5]/r[4] for r in rows],
 'nonzero_all': []
}
for k,a in arrs:
    for x in a.flatten():
        if abs(x)>1e-12: seqs['nonzero_all'].append(float(x))

def to_chr(y, mode):
    if mode=='byte':
        v=int(y)%256
        return chr(v) if 32<=v<=126 else None
    if mode=='print95':
        return chr(32+(int(y)%95))
    if mode=='hexlow':
        return '0123456789abcdef'[int(y)&15]
    if mode=='alnum62':
        abc='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
        return abc[int(y)%62]
    return None

def score(s):
    sc=0
    if len(s)==16: sc+=50
    if all(32<=ord(c)<=126 for c in s): sc+=30
    sc+=sum(c.isalnum() for c in s)
    sc+=10*bool(re.search(r'flag|FLAG|ctf|CTF',s))
    sc+=5*bool(re.search(r'[{}_-]',s))
    # not too repetitive
    sc-=max(0, len(s)-len(set(s)))
    return sc

cands=[]
scales=[1,2,4,8,10,16,31,32,50,64,95,100,127,128,255,256,512,1000,1024,4096,10000,65536]
methods=[('round',round),('floor',math.floor),('ceil',math.ceil)]
cmodes=['byte','print95','hexlow','alnum62']
for name,vals in seqs.items():
    for scale in scales:
        for mname,func in methods:
            nums=[func(abs(float(x))*scale) for x in vals]
            for cm in cmodes:
                chars=[]
                ok=True
                for y in nums:
                    ch=to_chr(y,cm)
                    if ch is None:
                        ok=False; ch='.'
                    chars.append(ch)
                s=''.join(chars)
                # windows of length 16 and full prefix
                outs=[]
                if len(s)>=16:
                    for off in range(min(len(s)-15,40)):
                        outs.append(s[off:off+16])
                else:
                    outs.append(s)
                for sub in outs:
                    if len(sub)==16 and all(32<=ord(c)<=126 for c in sub):
                        cands.append((score(sub),name,scale,mname,cm,sub))
# direct round*100 named first 16 specifically
named=[]
for label,x in [('b2_0',b2[0]),('b2_1',b2[1])]+[(f'b1_{i}',v) for i,v in enumerate(b1)]+[(f'W2p_{i}',v) for i,v in enumerate(W2[0])]+[(f'W2n_{i}',v) for i,v in enumerate(W2[1])]:
    named.append((label,float(x),round(abs(float(x))*100)%256))
print('\nnamed round(abs(x)*100)%256')
for item in named:
    print(item, chr(item[2]) if 32<=item[2]<=126 else '.')

# unique ranked
cands.sort(reverse=True)
seen=set(); out=[]
for c in cands:
    s=c[-1]
    if s in seen: continue
    seen.add(s); out.append(c)
    if len(out)>=200: break
print('\nTOP')
for c in out[:120]:
    print(f'score={c[0]:3d} seq={c[1]:18s} scale={c[2]:6g} method={c[3]:5s} char={c[4]:8s} s={c[5]!r}')
Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/float_candidate_search_top.txt').write_text('\n'.join(f'score={c[0]} seq={c[1]} scale={c[2]} method={c[3]} char={c[4]} s={c[5]!r}' for c in out)+'\n')
