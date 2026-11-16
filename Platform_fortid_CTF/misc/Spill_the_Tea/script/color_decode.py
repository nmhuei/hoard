import color_area as a
import bit_solver as b
import numpy as np
known=(a.white|a.black)[b.rr,b.cc]
val=a.black[b.rr,b.cc].astype(np.uint8)
print('known bits:',known.sum(),'of',len(known))
for ecc in [2,3,0,1]:
 for mask in range(8):
  report,msg=b.decode(ecc,mask,known,val)
  print('ecc',ecc,'mask',mask,'syndrome',sum(x[0] for x in report),'blocks',report,'decoded',[x[:15].hex() if x else None for x in msg],flush=True)
