import cv2
import numpy as np
from pathlib import Path
S=Path(__file__).resolve().parent
im=cv2.imread(str(S.parent/'challenge/flag.jpg'))
P=np.load(S/'grid_affine_refined.npy')
R,C=np.indices((41,41))
PATCHES=[]
for dy in np.linspace(-.43,.43,23):
 for dx in np.linspace(-.43,.43,23):
  x=(P[0]+(C+.5+dx)*P[2]+(R+.5+dy)*P[4])*4
  y=(P[1]+(C+.5+dx)*P[3]+(R+.5+dy)*P[5])*4
  PATCHES.append(cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR))
A=np.stack(PATCHES,axis=2)
B,G,R=A[:,:,:,0],A[:,:,:,1],A[:,:,:,2]
pwhite=((B>160)&(G>160)&(R>160)).mean(axis=2)
pblack=((B>19)&(B<32)&(G>18)&(G<34)&(R>19)&(R<36)&((R-B)<11)).mean(axis=2)
ptea=((R-B)>10).mean(axis=2)
target=np.array([[i in (0,6) or j in (0,6) or (2<=i<=4 and 2<=j<=4) for j in range(7)] for i in range(7)])
for name,r,c in [('TR',0,34),('BL',34,0),('TL',0,0)]:
 for v,tag in [(True,'black'),(False,'white')]:
  sub=pwhite[r:r+7,c:c+7][target==v]
  blk=pblack[r:r+7,c:c+7][target==v]
  tea=ptea[r:r+7,c:c+7][target==v]
  print(name,tag,'pwhite',np.round(np.quantile(sub,[0,.1,.5,.9,1]),2),'pblack',np.round(np.quantile(blk,[0,.1,.5,.9,1]),2),'tea',np.round(np.quantile(tea,[0,.1,.5,.9,1]),2))
white=pwhite>.30
black=(pblack>.25)&(pwhite<.20)
print('classifications',white.sum(),black.sum(),(white&black).sum())
for name,r,c in [('TR',0,34),('BL',34,0),('TL',0,0)]:
 kw=white[r:r+7,c:c+7];kb=black[r:r+7,c:c+7]
 print('known',name,int((kw|kb).sum()),'misclass',int((kw&target).sum()+(kb&(~target)).sum()))
import qrcode
print('header optical features:')
for k,(r,c) in enumerate([(40,40),(40,39),(39,40),(39,39),(38,40),(38,39),(37,40),(37,39)]):
 print('HEAD',k,r,c,round(pwhite[r,c],3),round(pblack[r,c],3),round(ptea[r,c],3))
core=np.zeros((23,23),bool)
core[5:18,5:18]=True
allwhite=(B>160)&(G>160)&(R>160)
allblack=(B>19)&(B<32)&(G>18)&(G<34)&(R>19)&(R<36)&((R-B)<11)
pwc=allwhite[:,:,core.ravel()].mean(axis=2)
pbc=allblack[:,:,core.ravel()].mean(axis=2)
for name,r,c in [('TR',0,34),('BL',34,0),('TL',0,0)]:
 for v,tag in [(True,'black'),(False,'white')]:
  x=pwc[r:r+7,c:c+7][target==v]
  print('CORE',name,tag,np.round(np.quantile(x,[0,.1,.5,.9,1]),2))
