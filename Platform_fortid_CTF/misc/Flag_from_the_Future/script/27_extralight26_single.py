import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
from scipy.signal import convolve2d
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
def render(ch, fp, size):
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(ch)
    w,h=r-l,b-t
    cv=Image.new("L",(w+10,h+10),0)
    d=ImageDraw.Draw(cv)
    d.text((5-l,5-t),ch,font=f,fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def crop(g):
    ys,xs=np.where(g==1)
    return g[ys.min()-1:ys.max()+2, xs.min()-1:xs.max()+2]
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans-ExtraLight.ttf"
size=26
for ch in "FortID{":
    g=render(ch, fp, size)
    g1=life(g)
    c=crop(g1)
    # check full-height empty cols inside?
    colsum=c.sum(axis=0)
    empty=np.where(colsum==0)[0]
    print(f"{ch} pre{g.shape} live{int(g.sum())} next{c.shape} live{int(c.sum())} emptycols{empty.tolist()}")
