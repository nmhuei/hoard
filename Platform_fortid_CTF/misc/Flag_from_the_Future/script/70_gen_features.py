import os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import convolve,label
p='../challenge/screenshot.png'
im=np.asarray(Image.open(p).convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=int);k[1,1]=0
def step(a):
 n=convolve(a,k,mode='constant')
 return ((n==3)|((n==2)&(a==1))).astype(np.uint8)
def desc(a):
 b=step(a)
 num=label(a,np.ones((3,3)))[1]
 iso=(a*(convolve(a,k,mode='constant')==0)).sum()
 stable=(a*b).sum()/a.sum()
 return (int(a.sum()),num,round(stable,3),int(iso))
print('actual',desc(obs))
folder='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/'
for ft,sz in [('DejaVuSans.ttf',20),('DejaVuSansCondensed.ttf',24),('DejaVuSans-ExtraLight.ttf',25)]:
 f=ImageFont.truetype(folder+ft,sz)
 s='FortID{quantum_circuits_through_time}'
 while f.getlength(s)>360:s=s[:-2]+'}'
 c=Image.new('L',(382,36))
 ImageDraw.Draw(c).text((6,5),s,font=f,fill=255,anchor='lt')
 a=(np.asarray(c)>=128).astype(np.uint8)
 print(ft,sz,len(s))
 for i in range(0,31):
  if i<15 or i%5==0:print(i,desc(a))
  a=step(a)
