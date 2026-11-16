import solve_advanced as s,numpy as np,qrcode.util as u,qrcode.base as base
v=np.load('warp_gray.npy')
obs=np.array([int(v[r,c]<55) for r,c in s.coords])
w=np.array([int(v[r,c]>150) for r,c in s.coords]); b=np.array([int(v[r,c]<35) for r,c in s.coords]); trusted=w|b
for ecc in [1,0,3,2]:
 blocks=base.rs_blocks(6,ecc);dc=[z.data_count for z in blocks];seq=[(j,k) for k in range(max(dc)) for j in range(len(dc)) if k<dc[j]]
 print('ECC',ecc,'databytes',sum(dc))
 for mask in range(8):
  func=u.mask_func(mask)
  unc=obs^np.array([func(int(r),int(c)) for r,c in s.coords],dtype=np.uint8)
  for prefix in [b'FortID{',b'FLAG{',b'https://']:
   # Predict mode + length 8 bits and prefix, ignoring rest
   length=79 if mask==3 else 112 if mask==7 else 35
   if length>sum(dc)-2:continue
   buf=u.BitBuffer();buf.put(4,4);buf.put(length,8)
   for x in prefix:buf.put(x,8)
   match=bad=total=0
   details=[]
   for ib in range(len(buf)):
    origbyte=ib//8;bit=ib%8
    jj=next((i for i,(j,k) in enumerate(seq) if sum(dc[:j])+k==origbyte),None)
    if jj is None:continue
    physical=jj*8+bit
    if trusted[physical]:
     v0=buf.get(ib)
     match+=int(unc[physical]==v0);bad+=int(unc[physical]!=v0);total+=1
    details.append(('.' if not trusted[physical] else str(unc[physical])))
   print('mask',mask,'prefix',prefix,'match',match,'errors',bad,'known',total,'decoded',''.join(details))
