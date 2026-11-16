#!/usr/bin/env python3
import numpy as np,string,sys
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from pathlib import Path
prefix=sys.argv[1]
W,H=512,116
abc=string.ascii_letters+string.digits+'_-}'
font=ImageFont.truetype('/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/DejaVuSansMono-Bold.ttf',16)
def bm(s):
 im=Image.new('L',(W,H))
 ImageDraw.Draw(im).text((48,44),s,font=font,fill=255,anchor='lt')
 return (np.asarray(im)>=128)
base=bm(prefix)
@lru_cache(None)
def single(i,c): return bm(prefix+' '*i+c)&~base
@lru_cache(None)
def pair(i,c,d):return bm(prefix+' '*i+c+d)^(base|single(i,c)|single(i+1,d))
img=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[img[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
target=np.zeros((H,W),dtype=bool);target[32:68,41:423]=obs
ends=[max(0,min(382,int(7+font.getlength('X'*n))-19)) for n in range(len(prefix)+1,len(prefix)+4)]
with open('83_data.txt','w') as f:
 print(W,H,len(abc),3,*ends,file=f)
 print(' '.join(str(ord(c)) for c in abc),file=f)
 def dump(a):
  y,x=np.where(a)
  z=y*W+x
  print(len(z),' '.join(map(str,z)),file=f)
 dump(base)
 for i in range(3):
  for c in abc:dump(single(i,c))
 for i in range(2):
  for c in abc:
   for d in abc:dump(pair(i,c,d))
 dump(target)
print('Ready',repr(prefix),'cutoffs',ends,'base',int(base.sum()),'data bytes',Path('83_data.txt').stat().st_size,flush=True)
