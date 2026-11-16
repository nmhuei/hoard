import color_area as a
import bit_solver as b
import numpy as np
for wb in [.15,.25,.30,.40]:
 for bb in [.08,.12,.16,.20,.25,.30]:
  white=a.pwhite>wb
  black=(a.pblack>bb)&(a.pwhite<wb*.75)
  known=(white|black)[b.rr,b.cc]
  val=black[b.rr,b.cc].astype(np.uint8)
  stats=[]
  for mask in range(8):
   x,msg=b.decode(2,mask,known,val)
   stats.append((sum(z[0] for z in x),mask,[(z[0],z[1],z[2]) for z in x]))
  stats.sort()
  print('thr',wb,bb,'known',int(known.sum()),'TOP',stats[:3],flush=True)
