import color_area as a
import bit_solver as b
import numpy as np
for wb,bb in [(0.3,0.25),(0.25,0.16),(0.4,0.2)]:
 white=a.pwhite>wb
 black=(a.pblack>bb)&(a.pwhite<wb*.75)
 known=(white|black)[b.cc,b.rr]
 val=black[b.cc,b.rr].astype(np.uint8)
 scores=[]
 for mask in range(8):
  rep,msg=b.decode(2,mask,known,val)
  scores.append((sum(x[0] for x in rep),mask,rep))
 print('transposed',wb,bb,'known',known.sum(),'top',sorted(scores)[:4])
