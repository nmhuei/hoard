import solve_advanced as s
import numpy as np, qrcode.util as q
v=np.load('warp_gray.npy')
for t in [35,50,75,100,140]:
 raw=np.array([int(v[r,c]<t) for r,c in s.coords])
 print('threshold',t,'raw',''.join(map(str,raw[:24])))
 for mask in range(8):
  bits=[int(raw[i])^q.mask_func(mask)(*s.coords[i]) for i in range(48)]
  print('mask',mask,'header',''.join(map(str,bits[:12])),'len',int(''.join(map(str,bits[4:12])),2))
