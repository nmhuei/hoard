import bit_solver as m
import numpy as np
w,b,stdmax,neut,whitef=140,60,15,.8,.1
bright=(m.q90>w)&(m.whitefrac>whitef)
dark=(m.q90<b)&(m.std<stdmax)&(m.neutralfrac>neut)
known=bright|dark;val=dark
for name,r,c in [('TL',0,0),('TR',0,34),('BL',34,0)]:
 rrs,ccs=np.indices((7,7))
 truth=(rrs==0)|(rrs==6)|(ccs==0)|(ccs==6)|((rrs>=2)&(rrs<=4)&(ccs>=2)&(ccs<=4))
 sub=known[r:r+7,c:c+7];pred=val[r:r+7,c:c+7]
 err=np.where((pred!=truth)&sub)
 print(name,'known',sub.sum(),'errors',len(err[0]))
 for dr,dc in zip(*err):
  ir,ic=r+dr,c+dc
  print('wrong',ir,ic,'expected',int(truth[dr,dc]),'read',int(pred[dr,dc]),'q50',round(m.q50[ir,ic],1),'q90',round(m.q90[ir,ic],1),'std',round(m.std[ir,ic],1),'neutral',round(m.neutralfrac[ir,ic],1))
