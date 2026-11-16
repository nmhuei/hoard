import numpy as np, requests, urllib3, time
urllib3.disable_warnings()
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
W1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,16))
pairs=[]
for row in W1:
    nz=np.where(abs(row)>1e-7)[0].tolist(); a,b=nz
    pairs.append((a,b) if abs(row[a])>=abs(row[b]) else (b,a))
def join(ps, flip=False):
    return ''.join(f'{(l if flip else h):x}{(h if flip else l):x}' for h,l in ps)
arr=[x for p in pairs for x in p]
inv=[0]*16
for i,v in enumerate(arr): inv[v]=i
cands=[('invflat',''.join(f'{x:x}' for x in inv)),('byhi',''.join(f'{h:x}{l:x}' for h,l in sorted(pairs))),('bylo',''.join(f'{h:x}{l:x}' for h,l in sorted(pairs,key=lambda p:p[1]))),('lohi',join(pairs,True))]
url='https://d19f0767-2712-4178-a6a2-8abd353a8984.172.31.102.101.nip.io/api/verify'
for name,s in cands:
    r=requests.post(url,json={'password':s},verify=False,timeout=4)
    print(name, s, r.status_code, r.text.strip())
    time.sleep(0.1)
