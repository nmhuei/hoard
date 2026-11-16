import cv2, numpy as np, qrcode
from pathlib import Path
S=Path(__file__).parent
im=cv2.resize(cv2.imread(str(S.parent/'challenge/flag.jpg')),(1152,2048))
P=np.load(S/'grid_affine_refined.npy')
def sample(r,c):
 x=(P[0]+(c+.5)*P[2]+(r+.5)*P[4])*2
 y=(P[1]+(c+.5)*P[3]+(r+.5)*P[5])*2
 return im[round(y),round(x)].tolist()
coords=[(8,c) for c in range(40,32,-1)]+[(r,8) for r in range(34,41)]
print('observed',[(p,sample(*p)) for p in coords])
for ecc in [1,0,3,2]:
 for mask in range(8):
  q=qrcode.QRCode(version=6,error_correction=ecc)
  q.modules_count=41
  q.modules=[[None]*41 for _ in range(41)]
  q.setup_type_info(False,mask)
  score=0
  for r,c in coords:
   brightness=np.mean(sample(r,c))
   sign=1 if q.modules[r][c] else -1
   score+=sign*(120-brightness)/120
  print(ecc,mask,round(score,2))
