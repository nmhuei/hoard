import os,glob,pygame
import numpy as np
from PIL import Image
from scipy.ndimage import convolve
from numpy.lib.stride_tricks import sliding_window_view
os.environ['SDL_VIDEODRIVER']='dummy'
pygame.font.init()
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=int);k[1,1]=0
res=[]
for fp in glob.glob('/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/*.ttf'):
 for size in range(16,38):
  f=pygame.font.Font(fp,size)
  surf=f.render('FortID{',True,(255,255,255),(0,0,0))
  pg=pygame.surfarray.array3d(surf).transpose((1,0,2))
  h,w=pg.shape[:2]
  a=np.zeros((h+46,w+46),dtype=np.uint8)
  a[23:23+h,23:23+w]=(pg[:,:,0]>=128)
  for N in range(1,16):
   n=convolve(a,k,mode='constant')
   a=((n==3)|((a==1)&(n==2))).astype(np.uint8)
   yy,xx=np.where(a)
   if len(xx)==0:continue
   l,r=max(0,xx.min()-1),min(a.shape[1]-1,xx.max()+1)
   t,b=max(0,yy.min()-1),min(a.shape[0]-1,yy.max()+1)
   pat=a[t:b+1,l:r+1]
   hh,ww=pat.shape
   if hh>=36 or ww>250:continue
   q=ww-2
   win=sliding_window_view(obs,(hh,ww))[:min(15,37-hh),:26,:,:q]
   tp=np.einsum('ij,abij->ab',pat[:,:q],win,optimize=True)
   den=win.sum((2,3))+pat[:,:q].sum()
   sc=2*tp/(den+0.00001)
   idx=np.unravel_index(np.argmax(sc),sc.shape)
   res.append((float(sc[idx]),os.path.basename(fp),size,N,idx[1],idx[0],int(tp[idx]),ww,hh))
for r in sorted(res,reverse=True)[:30]:print(r)
