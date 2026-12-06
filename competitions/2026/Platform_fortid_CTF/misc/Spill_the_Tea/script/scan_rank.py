import linear_recover as l
import numpy as np,qrcode.util as u
baseline,A,names=l.make(3)
maskbits=np.array([u.mask_func(3)(int(r),int(c)) for r,c in l.s.coords],dtype=np.uint8)
for ch in [3,5,7,9]:
 for st in [3,5,7,10,15]:
  obs,selected,D=l.getobs(ch=ch,st=st)
  ix=np.where(selected)[0]
  rank,bad,solution,_=l.gauss([A[i] for i in ix],(baseline^maskbits)[ix]^obs[ix],len(names))
  print(ch,st,int(D.sum()),rank,bad,flush=True)
