import os,glob
import numpy as np
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import convolve
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),int);k[1,1]=0
F='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf'
res=[]
for fp in glob.glob(F+'/*.ttf'):
 for size in range(16,38):
  f=ImageFont.truetype(fp,size)
  for x0 in (4,6,8,10,12):
   for y0 in (3,5,7,9):
    cv=Image.new('L',(382,36),0)
    ImageDraw.Draw(cv).text((x0,y0),'FortID{',font=f,fill=255,anchor='lt')
    a=(np.asarray(cv)>=128).astype(np.uint8)
    right=min(382,int(x0+f.getlength('FortID{')-3))
    o=obs[:,:right].ravel()
    neighbor=convolve(a,k,mode='constant')[:,:right].ravel()
    feat=(a[:,:right].ravel()*9+neighbor).astype(int)
    positive=np.bincount(feat,weights=o,minlength=18)
    total=np.bincount(feat,minlength=18)
    pcount=positive.sum()
    # scores: optimize rule by ranking likelihood per neighbor state, maximum of F1 at 18 thresholds
    order=np.argsort(-positive/(total+1e-10))
    tp=np.cumsum(positive[order])
    pp=np.cumsum(total[order])
    scores=2*tp/(pcount+pp+1e-10)
    best_idx=np.argmax(scores)
    res.append((float(scores[best_idx]),os.path.basename(fp),size,x0,y0,right,','.join(map(str,order[:best_idx+1]))))
for r in sorted(res,reverse=True)[:30]:print(r)
