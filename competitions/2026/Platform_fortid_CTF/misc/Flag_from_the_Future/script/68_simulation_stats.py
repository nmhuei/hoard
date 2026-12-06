#!/usr/bin/env python3
import numpy as np, os, glob, random
from PIL import Image,ImageFont,ImageDraw
from scipy.signal import convolve2d
from scipy.ndimage import label
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.array([[int(im[y+3,x+9]>127) for x in range(0,382*8,8)] for y in range(0,36*8,8)],dtype=np.uint8)
def met(g):
 yy,xx=np.where(g)
 lab,num=label(g,np.ones((3,3)))
 h=yy.max()-yy.min()+1 if len(yy) else 0
 w=xx.max()-xx.min()+1 if len(xx) else 0
 return np.array([g.sum(),num,h, w,(np.count_nonzero(g.sum(0)))])
def run(g):
 k=np.ones((3,3),dtype=int);k[1,1]=0
 n=convolve2d(g,k,mode='same',boundary='fill')
 return ((n==3)|((n==2)&(g==1))).astype(np.uint8)
print('obs',met(obs),flush=True)
rng=random.Random(30)
chars='abcdef0123456789_mnopqrstuvwxyz'
F='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf'
res=[]
for fp in glob.glob(F+'/*.ttf'):
 for size in range(18,31):
  font=ImageFont.truetype(fp,size)
  # use random medium-length strings matching bbox width exactly +/-5 by removing chars
  s='FortID{'+''.join(rng.choice(chars) for _ in range(45))+'}'
  while font.getlength(s)>363 and len(s)>10: s=s[:-2]+'}'
  if abs(font.getlength(s)-367)>30: continue
  c=Image.new('L',(382,36),0)
  ImageDraw.Draw(c).text((7,5),s,font=font,fill=255,anchor='lt')
  g=np.array(c)>=128
  for n in range(1,12):
   g=run(g)
   m=met(g)
   # no precise matching of characters, only stats
   sc=abs(m[0]-909)/909+abs(m[1]-112)/112 + abs(m[2]-27)/27*2 + abs(m[3]-371)/371
   res.append((sc,os.path.basename(fp),size,n,len(s),str(m)))
for r in sorted(res)[:35]: print('%6.3f %-32s size=%d N=%d chars=%d obs=%s'%r,flush=True)
