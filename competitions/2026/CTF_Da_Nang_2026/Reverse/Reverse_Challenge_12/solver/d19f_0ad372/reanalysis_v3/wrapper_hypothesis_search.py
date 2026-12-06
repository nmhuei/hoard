#!/usr/bin/env python3
import numpy as np
from pathlib import Path

ROOT=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372')
D=np.load(ROOT/'model_arrays_d19f_0ad372.npz')
W1=next(D[k] for k in D.files if D[k].shape==(8,16))
b1=next(D[k] for k in D.files if D[k].shape==(8,))
W2=next(D[k] for k in D.files if D[k].shape==(2,8))
b2=next(D[k] for k in D.files if D[k].shape==(2,))

# infer row pair order as high-weight position then low-weight position
pairs=[]
for i,row in enumerate(W1):
    nz=np.where(np.abs(row)>1e-7)[0].tolist()
    a,b=nz
    if abs(row[a])>=abs(row[b]): hi,lo=a,b
    else: hi,lo=b,a
    pairs.append((i,hi,lo))

false_probes={
 'A16':'A'*16,
 'space16':' '*16,
 'tilde16':'~'*16,
 'zero16':'0'*16,
 'candidate1':'RJaxxxxx9xAOOxx+',
 'candidate2':'CG<00000O0LEE00W',
 'candidate3':'ealxxxxxYx\\ccxxQ',
 'suffix_flag':'FLAG{3ba30d527d}',
 'suffix_lower':'flag{3ba30d527d}',
}
# candidate pool from prior files, deduped, limited to strings length 16
pool=[]
for p in [ROOT/'tooling'/'threshold_candidates_d19f.txt', Path('continuous_affine_nondegenerate.txt'), Path('affine_decode_candidates.txt')]:
    if not p.exists():
        continue
    for line in p.read_text(errors='ignore').splitlines():
        # accept formats containing s='...'
        if "s='" in line:
            frag=line.split("s='",1)[1].split("'",1)[0]
            # keep repr fragment mostly literal; do not unicode-decode dangling backslashes
            if len(frag)==16:
                pool.append(frag)
            elif len(frag.replace('\\','\\'))==16:
                pool.append(frag)
        elif len(line.strip())==16:
            pool.append(line.strip())
# seed visible candidates
pool += list(false_probes.values())
# dedupe while preserving order
seen=set(); pool2=[]
for s in pool:
    if s not in seen and len(s)==16:
        seen.add(s); pool2.append(s)
pool=pool2[:1200]

pair_hilo=[]
pair_lohi=[]
for _,hi,lo in pairs:
    pair_hilo += [hi,lo]
    pair_lohi += [lo,hi]
# map semantics: output model vector v[pos] = input_string[perm_index]
perms={
 'id':list(range(16)),
 'rev':list(reversed(range(16))),
 'pair_hilo_fill':pair_hilo,
 'pair_lohi_fill':pair_lohi,
}
# inverse maps: model positions receive chars according to inverse order
for name,perm in list(perms.items()):
    inv=[0]*16
    for si,mp in enumerate(perm):
        inv[mp]=si
    perms['inv_'+name]=inv

modes={
 'raw':lambda arr:arr,
 'div255':lambda arr:arr/255.0,
 'div127':lambda arr:arr/127.0,
 'printable01':lambda arr:(arr-32.0)/94.0,
 'center255':lambda arr:arr/127.5-1.0,
 'neg_center255':lambda arr:1.0-arr/127.5,
 'minus95':lambda arr:arr-95.0,
 'neg_minus95':lambda arr:95.0-arr,
 'minus64':lambda arr:arr-64.0,
 'neg_minus64':lambda arr:64.0-arr,
}
conds={
 'argmax1':lambda h,o:o[1]>o[0],
 'argmax0':lambda h,o:o[0]>o[1],
 'out1_pos':lambda h,o:o[1]>0,
 'out0_neg':lambda h,o:o[0]<0,
 'diff_gt_1':lambda h,o:o[1]-o[0]>1,
 'diff_gt_10':lambda h,o:o[1]-o[0]>10,
 'diff_lt_m1':lambda h,o:o[1]-o[0]<-1,
 'diff_lt_m10':lambda h,o:o[1]-o[0]<-10,
 'all_hidden_zero':lambda h,o:np.count_nonzero(h>1e-7)==0,
 'some_hidden_zero':lambda h,o:np.count_nonzero(h>1e-7)<8,
 'all_hidden_active':lambda h,o:np.count_nonzero(h>1e-7)==8,
}

def run(s, perm, mode):
    vals=np.array([ord(c) for c in s], dtype=np.float64)
    vals=vals[np.array(perm, dtype=int)]
    x=modes[mode](vals).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0).ravel()
    o=(h@W2.T+b2).ravel()
    return h,o

rows=[]
for pname,perm in perms.items():
  for mname in modes:
    # precompute false results
    fo={}
    for fname,s in false_probes.items():
        fo[fname]=run(s,perm,mname)
    for cname,cond in conds.items():
        bad=[fname for fname,(h,o) in fo.items() if cond(h,o)]
        # how many candidate pool entries would satisfy condition
        hits=[]
        for s in pool:
            h,o=run(s,perm,mname)
            if cond(h,o):
                hits.append((s,float(o[1]-o[0]),int(np.count_nonzero(h>1e-7)),float(o[0]),float(o[1])))
        rows.append((len(bad), -len(hits), pname,mname,cname,bad,hits[:12]))

rows.sort(key=lambda x:(x[0],x[1],x[2],x[3],x[4]))
print('pairs',pairs)
print('pool_size',len(pool))
print('\nTOP hypotheses with zero known-false accept and nonempty candidate hits')
shown=0
for badn,neghits,p,m,c,bad,hits in rows:
    if badn==0 and hits:
        shown+=1
        print(f'[{shown:02d}] perm={p} mode={m} cond={c} hits={-neghits}')
        for s,diff,act,o0,o1 in hits[:5]:
            print(f'     s={s!r} diff={diff:.6f} active={act} out=({o0:.6f},{o1:.6f})')
        if shown>=60:
            break
print('\nTOP hypotheses overall')
for idx,(badn,neghits,p,m,c,bad,hits) in enumerate(rows[:80],1):
    print(f'{idx:02d},bad={badn},hits={-neghits},perm={p},mode={m},cond={c},bad_names={"|".join(bad)}')
