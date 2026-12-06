#!/usr/bin/env python3
"""Scan prefix using cv2 cross-correlations over pixel positions and generations.
Tests first 30/40/50/60 cols where only known 'FortID{' can matter for N<=14."""
import os, glob, time
import cv2
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import convolve
cv2.setNumThreads(1)
I=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[I[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=np.uint8);k[1,1]=0
def evolve(a):
    n=convolve(a,k,mode='constant')
    return ((n==3)|((n==2)&(a==1))).astype(np.uint8)
F='/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf'
widths=[24,36,48,60]
results={w:[] for w in widths}
begin=time.time()
for ifont,fp in enumerate(glob.glob(F+'/*.ttf')):
 for sz in range(14,37):
  ft=ImageFont.truetype(fp,sz)
  im=Image.new('L',(240,116),0)
  ImageDraw.Draw(im).text((48,44),'FortID{',font=ft,fill=255,anchor='lt')
  a=(np.asarray(im)>=128).astype(np.uint8)
  for gen in range(1,21):
   a=evolve(a)
   for w in widths:
    tpl=obs[:,:w].astype(np.float32)
    aa=a.astype(np.float32)
    cross=cv2.matchTemplate(aa,tpl,cv2.TM_CCORR)
    # sum candidate in each 36xw crop: match with ones
    total=cv2.matchTemplate(aa,np.ones_like(tpl),cv2.TM_CCORR)
    scores=(np.sum(tpl)+total-2*cross)/(np.sum(tpl)+total+1e-8)
    # Candidate img starts at x=48,y=44; when text starts at x0,y0, patch begins at (48-x0,44-y0)
    small=scores[17:60,20:75]
    idx=np.unravel_index(np.argmin(small),small.shape)
    yy=idx[0]+17;xx=idx[1]+20
    x0=48-xx;y0=44-yy
    score=float(small[idx])
    results[w].append((score,os.path.basename(fp),sz,gen,x0,y0,round(float(cross[yy,xx])),round(float(total[yy,xx]))))
 print('finished font',ifont,os.path.basename(fp),'elapsed',round(time.time()-begin,1),flush=True)
for w in widths:
 print('===WIDTH',w,'OBS',int(obs[:,:w].sum()))
 for r in sorted(results[w])[:35]: print(r)
