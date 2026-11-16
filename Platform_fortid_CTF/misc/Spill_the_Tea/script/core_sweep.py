import color_area as a,bit_solver as b
import numpy as np
for wt in [.06,.09,.12,.16,.20,.25,.3]:
 for bt in [.17,.22,.27,.32]:
  w=a.pwc>wt
  z=(a.pblack>bt)&(a.pwc<wt*.5)
  known=(w|z)[b.rr,b.cc]
  val=z[b.rr,b.cc].astype(np.uint8)
  result=[]
  for mask in range(8):
   rep,_=b.decode(2,mask,known,val)
   result.append((sum(s[0] for s in rep),mask))
  print(wt,bt,'known',known.sum(),'best',sorted(result)[:3],flush=True)
