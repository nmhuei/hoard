import os,glob
import numpy as np
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import convolve
from numpy.lib.stride_tricks import sliding_window_view
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=int);k[1,1]=0
F='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/'
fonts=['DejaVuSans.ttf','DejaVuSansCondensed.ttf','DejaVuSans-ExtraLight.ttf','DejaVuSansMono.ttf']
res=[]
for fn in fonts:
 for size in range(18,34):
  f=ImageFont.truetype(F+fn,size)
  for track in range(-2,13):
   cv=Image.new('L',(290,100))
   draw=ImageDraw.Draw(cv);pos=36
   for ch in 'FortID{':
    draw.text((round(pos),38),ch,font=f,fill=255,anchor='lt')
    pos+=f.getlength(ch)+track
   a=(np.asarray(cv)>=128).astype(np.uint8)
   for N in range(1,16):
    n=convolve(a,k,mode='constant')
    a=((n==3)|((a==1)&(n==2))).astype(np.uint8)
    yy,xx=np.where(a)
    if len(xx)==0:continue
    l,r=max(0,xx.min()-1),min(289,xx.max()+1)
    t,b=max(0,yy.min()-1),min(99,yy.max()+1)
    pat=a[t:b+1,l:r+1]
    h,w=pat.shape
    if h>=36 or w>260:continue
    q=w-2
    wins=sliding_window_view(obs,(h,w))[:min(14,37-h),:15,:,:q]
    tp=np.einsum('ij,abij->ab',pat[:,:q],wins,optimize=True)
    den=wins.sum((2,3))+pat[:,:q].sum()
    sc=2*tp/(den+0.00001)
    idx=np.unravel_index(np.argmax(sc),sc.shape)
    res.append((float(sc[idx]),fn,size,track,N,int(idx[1]),int(idx[0]),int(tp[idx]),w,h))
 print(fn,'done',flush=True)
for r in sorted(res,reverse=True)[:50]:print(r)
