import solve_advanced as s,numpy as np,qrcode.util as u,qrcode.base as base
from scipy.ndimage import gaussian_filter
v=np.load('warp_gray.npy')
for mask in [3,7]:
 print('== MASK',mask)
 obs=np.array([int(v[r,c]<45) for r,c in s.coords],dtype=np.uint8)
 m=np.array([u.mask_func(mask)(int(r),int(c)) for r,c in s.coords],dtype=np.uint8)
 data=obs^m
 for ecc in [1,0,3]:
  blocks=base.rs_blocks(6,ecc);dc=[x.data_count for x in blocks];n=len(blocks)
  seq=[(j,k) for k in range(max(dc)) for j in range(n) if k<dc[j]]
  b=np.zeros((sum(dc),8),dtype=np.uint8);q=np.zeros((sum(dc),8))
  for i,(j,k) in enumerate(seq):
   t=sum(dc[:j])+k
   b[t]=data[i*8:i*8+8]
   q[t]=np.array([min(1,abs(float(v[r,c])-35)/150) for r,c in s.coords[i*8:i*8+8]])
  byt=np.packbits(b,axis=1).reshape(-1).tolist()
  bits=b.ravel().tolist()
  count=int(''.join(map(str,bits[4:12])),2)
  payload=bits[12:12+8*min(count,120)]
  text=''.join(chr(int(''.join(map(str,payload[i:i+8])),2)) if len(payload[i:i+8])==8 and 32<=int(''.join(map(str,payload[i:i+8])),2)<=126 else '?' for i in range(0,len(payload),8))
  print('ecc',ecc,'length',count,'bytes first20',byt[:20],'decoded',repr(text[:100]))
