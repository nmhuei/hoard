exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
import time
s='FortID{R3'
ch=string.ascii_letters+string.digits+'_-}'
results=[]
t0=time.time()
for i,c in enumerate(ch):
 for d in ch:
  a=forward(s+c+d)
  v=np.count_nonzero(a!=obs,axis=0)
  f=int(np.flatnonzero(v)[0]) if v.any() else 382
  results.append((-f,int(v[:110].sum()),int(v[:125].sum()),c+d))
 if i%10==0:print('DONE',i,'elapsed',round(time.time()-t0),flush=True)
for r in sorted(results)[:75]:print(r)
