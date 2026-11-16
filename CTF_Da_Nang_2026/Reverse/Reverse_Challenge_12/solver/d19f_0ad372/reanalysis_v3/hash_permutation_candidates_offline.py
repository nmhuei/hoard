import numpy as np, hashlib
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
W1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,16))
pairs=[]
for row in W1:
    nz=np.where(abs(row)>1e-7)[0].tolist(); a,b=nz
    pairs += [a,b] if abs(row[a])>=abs(row[b]) else [b,a]
inv=[0]*16
for i,v in enumerate(pairs): inv[v]=i
perms=[('flat',pairs),('inv',inv),('revflat',list(reversed(pairs))),('revinv',list(reversed(inv)))]
sha='0ad372171fcc693dffd0edfbcb4e8f9fb4d8fdda80545bcf71995d86bf768aec'
suffix='3ba30d527d'
seeds=[('sha',sha),('sha0',sha[:32]),('sha1',sha[-32:]),('suffix4',suffix*4),('suffix_sha',suffix+sha),('sha_suffix',sha+suffix),('md5sha',hashlib.md5(sha.encode()).hexdigest()),('sha1sha',hashlib.sha1(sha.encode()).hexdigest())]
def take(seed,perm,off=0):
    src=(seed*5)[off:off+80]
    return ''.join(src[i] for i in perm)
seen=[]; rows=[]
for seedname,seed in seeds:
    for pname,perm in perms:
        for off in range(0, min(32,len(seed))):
            s=take(seed,perm,off)
            for tag,v in [('raw',s),('upper',s.upper()),('rev',s[::-1])]:
                if len(v)==16 and v not in seen:
                    seen.append(v); rows.append((seedname,pname,off,tag,v))
out='/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/hash_permutation_candidates.txt'
open(out,'w').write('\n'.join(f'{seed} {perm} off={off} {tag} {v}' for seed,perm,off,tag,v in rows)+'\n')
print('generated',len(rows),'->',out)
for r in rows[:40]: print(r)
