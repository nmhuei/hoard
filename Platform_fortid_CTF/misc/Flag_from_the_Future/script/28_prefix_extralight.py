import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os
p="/home/light/Workspace/CTF/Platform_fortid_CTF/misc/Flag_from_the_Future/challenge/screenshot.png"
im=np.array(Image.open(p).convert("L"))
H,W=im.shape
ox,oy=6,0
nx,ny=382,36
obs=np.zeros((ny,nx),dtype=np.uint8)
for j,y in enumerate(range(oy+3, H-3, 8)):
    for i,x in enumerate(range(ox+3, W-3, 8)):
        obs[j,i]=1 if im[y-2:y+3, x-2:x+3].mean()>127 else 0
from scipy.signal import convolve2d
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
def render(text, fp, size):
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(text)
    w,h=r-l,b-t
    cv=Image.new("L",(w+10,h+10),0)
    d=ImageDraw.Draw(cv)
    d.text((5-l,5-t),text,font=f,fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def crop(g):
    ys,xs=np.where(g==1)
    return g[max(0,ys.min()-1):ys.max()+2, max(0,xs.min()-1):xs.max()+2]
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
for fn in ["DejaVuSans-ExtraLight.ttf"]:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    for size in [24,26,28]:
        for prefix in ["FortID{","FortID"]:
            g=render(prefix,fp,size)
            g1=crop(life(g))
            best=1e9
            bestpos=None
            for dy in range(0,12):
                for dx in range(0,80):
                    h,w=g1.shape
                    if dy+h>obs.shape[0] or dx+w>obs.shape[1]:
                        continue
                    sub=obs[dy:dy+h, dx:dx+w]
                    sc=np.sum(sub!=g1)/(h*w)
                    if sc<best:
                        best=sc
                        bestpos=(dy,dx)
            print(f"{fn} {size} {prefix} score {best:.4f} pos {bestpos} pat{g1.shape}")
