from pathlib import Path
import cv2,numpy as np
S=Path(__file__).resolve().parent
im=cv2.resize(cv2.imread(str(S.parent/'challenge/flag.jpg')),(1152,2048))
P=np.load(S/'grid_affine_refined.npy')
R,C=np.indices((41,41))
patch=[]
for dy in np.linspace(-.28,.28,9):
 for dx in np.linspace(-.28,.28,9):
  x=(P[0]+(C+.5+dx)*P[2]+(R+.5+dy)*P[4])*2
  y=(P[1]+(C+.5+dx)*P[3]+(R+.5+dy)*P[5])*2
  patch.append(cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR))
patch=np.stack(patch,axis=2)
med=np.median(patch,axis=2)
q90=np.quantile(patch,.9,axis=2)
for name,r,c in [('TR',0,34),('BL',34,0),('TL',0,0),('ALIGN',32,32)]:
 print(name)
 n=5 if name=='ALIGN' else 7
 for dr in range(n):
  print(' '.join('%03d,%03d,%03d'%tuple(med[r+dr,c+dc].astype(int)) for dc in range(n)))
for r in range(26,41):
 print('MAP',r,''.join('.' if med[r,c].mean()>155 else ('#' if med[r,c].mean()<45 else 'x') for c in range(25,41)))
