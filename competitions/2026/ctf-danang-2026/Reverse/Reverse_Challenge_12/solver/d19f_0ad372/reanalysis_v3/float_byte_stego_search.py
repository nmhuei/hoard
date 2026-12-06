import numpy as np, struct, math, itertools, re
from pathlib import Path
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
arrays=[]
for k in D.files:
    a=D[k]
    if getattr(a,'dtype',None)==object: continue
    if a.dtype.kind in 'fc': arrays.append((k,a.astype(np.float32).ravel()))
orders=[]
# named sequences
for name,arr in arrays:
    bs=b''.join(struct.pack('<f',float(x)) for x in arr)
    orders.append((name+'_le',bs)); orders.append((name+'_be',b''.join(struct.pack('>f',float(x)) for x in arr)))
# combined in tensor order and reverse
allfloats=np.concatenate([a for _,a in arrays])
orders.append(('all_le', b''.join(struct.pack('<f',float(x)) for x in allfloats)))
orders.append(('all_be', b''.join(struct.pack('>f',float(x)) for x in allfloats)))
orders.append(('all_le_revfloat', b''.join(struct.pack('<f',float(x)) for x in allfloats[::-1])))
# only nonzero floats
nz=np.array([x for x in allfloats if abs(float(x))>1e-8], dtype=np.float32)
orders.append(('nz_le', b''.join(struct.pack('<f',float(x)) for x in nz)))
orders.append(('nz_be', b''.join(struct.pack('>f',float(x)) for x in nz)))

def score(s):
    if len(s)!=16: return -999
    if not all(32<=ord(c)<=126 for c in s): return -999
    sc=sum(c.isalnum() for c in s)
    sc+=15*all(c in '0123456789abcdefABCDEF' for c in s)
    sc+=8*bool(re.search(r'flag|ctf|auth|pass|key',s,re.I))
    sc+=5*any(c in '_-{}' for c in s)
    sc-=3*max(0,max(s.count(c) for c in set(s))-3)
    return sc
cands=[]
for oname,bs in orders:
    transforms=[]
    transforms.append(('raw',bs))
    transforms.append(('rev',bs[::-1]))
    for key in [0x20,0x42,0x55,0x5a,0x7f,0x80,0xff]:
        transforms.append((f'xor{key:02x}',bytes([b^key for b in bs])))
    # low/mid/high byte streams of each float
    if len(bs)%4==0:
        for off in range(4): transforms.append((f'byte{off}',bs[off::4]))
        for off in range(4): transforms.append((f'byte{off}_xorff',bytes([b^0xff for b in bs[off::4]])))
    for tname,tb in transforms:
        for i in range(0,max(0,len(tb)-15)):
            chunk=tb[i:i+16]
            s=''.join(chr(b) for b in chunk)
            sc=score(s)
            if sc>20: cands.append((sc,oname,tname,i,s))
# also numeric transforms from floats
floatseqs=[]
for name,arr in arrays+[('all',allfloats),('nz',nz)]:
    vals=[float(x) for x in arr]
    for scale in [10,31,32,50,64,95,100,127,128,255,256,512,1000,4096,10000,65536,1e6]:
        for method in ['round','floor','ceil']:
            out=[]
            for x in vals:
                y=abs(x)*scale
                if method=='round': v=round(y)
                elif method=='floor': v=math.floor(y)
                else: v=math.ceil(y)
                out.append(v&255)
            for cmode in ['byte','print95','xorff_print95']:
                if cmode=='byte': s=''.join(chr(v) for v in out)
                elif cmode=='print95': s=''.join(chr(32+(v%95)) for v in out)
                else: s=''.join(chr(32+((v^255)%95)) for v in out)
                for i in range(max(0,len(s)-15)):
                    sub=s[i:i+16]; sc=score(sub)
                    if sc>20: cands.append((sc,name,f'{method}{scale:g}_{cmode}',i,sub))
cands.sort(reverse=True)
seen=set(); lines=[]
for sc,on,tn,i,s in cands:
    if s in seen: continue
    seen.add(s); lines.append(f'score={sc:03d} src={on}/{tn}@{i} s={s!r}')
    if len(lines)>=200: break
Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/float_byte_stego_candidates.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:100]))
