import numpy as np, hashlib, requests, urllib3, time
from pathlib import Path
urllib3.disable_warnings()
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
W1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,16))
pairs=[]
for row in W1:
    nz=np.where(abs(row)>1e-7)[0].tolist(); a,b=nz
    if abs(row[a])>=abs(row[b]): pairs += [a,b]
    else: pairs += [b,a]
inv=[0]*16
for i,v in enumerate(pairs): inv[v]=i
perms=[('flat',pairs),('inv',inv),('revflat',list(reversed(pairs))),('revinv',list(reversed(inv)))]
model=getattr(Path('validator_d19f.tflite'), 'read_bytes')
sha=hashlib.sha256(model).hexdigest()
suffix='3ba30d527d'
seeds=[]
for base in [sha, sha[:32], sha[-32:], suffix*4, suffix+sha, sha+suffix, hashlib.md5(model).hexdigest(), hashlib.sha1(model).hexdigest()]:
    if len(base)>=16: seeds.append(base)

def take(seed,perm,off=0):
    src=(seed*4)[off:off+64]
    return ''.join(src[i] for i in perm)
seen=[]
for seed in seeds:
    for pname,perm in perms:
        for off in range(0, min(32,len(seed))):
            s=take(seed,perm,off)
            for v in [s,s.upper(),s[::-1]]:
                if len(v)==16 and v not in seen: seen.append(v)
Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/hash_permutation_candidates.txt').write_text('\n'.join(seen)+'\n')
print('generated',len(seen),'top',seen[:20])
url='https://d19f0767-2712-4178-a6a2-8abd353a8984.172.31.102.101.nip.io/api/verify'
for s in seen[:12]:
    r=requests.post(url,json={'password':s},verify=False,timeout=4)
    print(repr(s),r.status_code,r.text.strip())
    if 'true' in r.text.lower(): break
    time.sleep(.08)
