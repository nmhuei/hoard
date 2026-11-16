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
def render_at(text, fp, size, x0, y0, W=382, H=36):
    f=ImageFont.truetype(fp, size)
    cv=Image.new("L",(W,H),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0), text, font=f, fill=255, anchor="lt")
    except:
        d.text((x0,y0), text, font=f, fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSansCondensed-BoldOblique.ttf"
size=18
x0,y0=9,7
g=render_at("FortID{",fp,size,x0,y0)
g1=life(g)
# compare left 150 cols
o=obs[:,:150]
t=g1[:,:150]
# overlay: 0=both dead (black), 1=both live (white), 2=obs live only (red: FN template miss), 3=template live only (blue: FP)
vis=np.zeros((36,150,3),dtype=np.uint8)
vis[(o==0)&(t==0)]=[0,0,0]
vis[(o==1)&(t==1)]=[255,255,255]
vis[(o==1)&(t==0)]=[255,0,0]
vis[(o==0)&(t==1)]=[0,100,255]
Image.fromarray(vis).resize((150*4,36*4),Image.NEAREST).save("/tmp/overlay.png")
print("mismatch",int(np.sum(o!=t)),"total",o.size)
print("saved")
