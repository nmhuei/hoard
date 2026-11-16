import os,glob
import numpy as np
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import convolve
from numpy.lib.stride_tricks import sliding_window_view
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=int);k[1,1]=0
F='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf'
res=[]
for fp in glob.glob(F+'/*.ttf'):
 for size in range(12,46):
  f=ImageFont.truetype(fp,size)
  cv=Image.new('L',(270,110),0)
  ImageDraw.Draw(cv).text((45,42),'FortID{',font=f,fill=255,anchor='lt')
  a=(np.asarray(cv)>=128).astype(np.uint8)
  for N in range(1,11):
   n=convolve(a,k,mode='constant');a=((n==3)|((a==1)&(n==2))).astype(np.uint8)
   yy,xx=np.where(a)
   if len(xx)==0:continue
   l,r=max(0,xx.min()-1),min(269,xx.max()+1)
   t,b=max(0,yy.min()-1),min(109,yy.max()+1)
   pat=a[t:b+1,l:r+1]
   h,w=pat.shape
   if h>35 or w>250:continue
   q=w-2
   wins=sliding_window_view(obs,(h,w))[:15,:26,:,:q]
   tp=np.einsum('ij,abij->ab',pat[:,:q],wins,optimize=True)
   ns=wins.sum((2,3))
   sc=2*tp/(ns+pat[:,:q].sum()+0.00001)
   idx=np.unravel_index(np.argmax(sc),sc.shape)
   res.append((float(sc[idx]),os.path.basename(fp),size,N,idx[1],idx[0],int(tp[idx]),w,h))
for r in sorted(res,reverse=True)[:50]:print(r)
