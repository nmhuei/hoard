import numpy as np
from pathlib import Path

models=[
 ('old0f33','arrays_from_validator_old_0f33d01d.npz'),
 ('new_e035','arrays_from_validator_new_e035f798.npz'),
 ('d19f','model_arrays_d19f_0ad372.npz'),
]

def get_arrays(p):
    z=np.load(p, allow_pickle=True)
    W1=b1=W2=b2=None
    for k in z.files:
        a=z[k]
        if getattr(a,'dtype',None)==object: continue
        if a.shape==(8,16): W1=a.astype(float)
        elif a.shape==(8,): b1=a.astype(float)
        elif a.shape==(2,8): W2=a.astype(float)
        elif a.shape==(2,): b2=a.astype(float)
    return W1,b1,W2,b2

def row_pairs(W1):
    pairs=[]
    for i,row in enumerate(W1):
        nz=np.where(abs(row)>1e-7)[0].tolist()
        a,b=nz
        if abs(row[a])>=abs(row[b]): hi,lo=a,b
        else: hi,lo=b,a
        pairs.append((hi,lo))
    return pairs

def hx(pairs, orient='hilo', order='row'):
    ps=list(pairs)
    if order=='revrow': ps=list(reversed(ps))
    s=''
    for h,l in ps:
        if orient=='hilo': s += f'{h:x}{l:x}'
        elif orient=='lohi': s += f'{l:x}{h:x}'
        elif orient=='sort': s += ''.join(f'{x:x}' for x in sorted([h,l]))
        elif orient=='rsort': s += ''.join(f'{x:x}' for x in sorted([h,l], reverse=True))
    return s

def perm_string(pairs):
    # positions in row order: hi0,lo0,hi1,lo1,... as hex chars
    return ''.join(f'{x:x}' for pair in pairs for x in pair)

def inv_perm_string(pairs):
    arr=[x for pair in pairs for x in pair]
    inv=[0]*16
    for i,v in enumerate(arr): inv[v]=i
    return ''.join(f'{x:x}' for x in inv)

def by_col_string(pairs):
    # order rows by hi or lo col then concat
    outs=[]
    for keyidx in [0,1,min,max,lambda p:p[0]^p[1],lambda p:(p[0]+p[1])&15]:
        if callable(keyidx): ps=sorted(pairs, key=keyidx)
        else: ps=sorted(pairs, key=lambda p:p[keyidx])
        outs.append(''.join(f'{h:x}{l:x}' for h,l in ps))
    return outs

all_candidates=[]
for label,p in models:
    W1,b1,W2,b2=get_arrays(p)
    pairs=row_pairs(W1)
    print('\n==',label,p)
    print('pairs', pairs)
    base=[]
    for order in ['row','revrow']:
        for orient in ['hilo','lohi','sort','rsort']:
            base.append((f'{order}/{orient}', hx(pairs,orient,order)))
    base.append(('flat',perm_string(pairs)))
    base.append(('invflat',inv_perm_string(pairs)))
    for i,s in enumerate(by_col_string(pairs)): base.append((f'bycol{i}',s))
    seen=set()
    for name,s in base:
        variants=[s,s.upper(),s[::-1],s.swapcase()]
        # also xor/rot nibble variants sometimes used to hide indices
        nums=[int(c,16) for c in s]
        for k in [1,2,3,4,5,6,7,8,15]:
            variants.append(''.join(f'{(x^k):x}' for x in nums))
            variants.append(''.join(f'{(x+k)&15:x}' for x in nums))
        for v in variants:
            if len(v)==16 and v not in seen:
                seen.add(v)
                all_candidates.append((label,name,v))
    for name,s in base:
        print(f'{name:14s} {s}')

# write only d19f candidates for live testing
out=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/structural_pair_candidates_d19f.txt')
lines=[]
seen=set()
for label,name,v in all_candidates:
    if label!='d19f': continue
    if v in seen: continue
    seen.add(v)
    # rank: exact raw row/hilo first, then raw lohi/rev, then transforms
    score=0
    if name=='row/hilo': score=100
    elif name=='row/lohi': score=90
    elif name=='revrow/hilo': score=80
    elif name=='revrow/lohi': score=70
    elif name in ('flat','invflat'): score=60
    elif name.startswith('bycol'): score=50
    if v.islower() and all(c in '0123456789abcdef' for c in v): score+=5
    lines.append((score,name,v))
lines.sort(reverse=True)
out.write_text('\n'.join(f'score={sc:03d} kind={name} s={v}' for sc,name,v in lines)+'\n')
print('\nwritten', out, 'count', len(lines))
print('top d19f:')
for sc,name,v in lines[:40]: print(f'{sc:03d} {name:14s} {v}')
