import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, string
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
from scipy.ndimage import distance_transform_edt
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSansCondensed.ttf"
size=22
x0,y0=8,8
# font object for advances
from PIL import ImageFont
font=ImageFont.truetype(fp,size)
def render_prefix(s):
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=font,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=font,fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def score_prefix(s):
    g=render_prefix(s)
    g1=life(g)
    # mask to prefix region: find rightmost live in g1 (template successor) +2, compare obs vs template in x0-1 .. x_right+1
    ys,xs=np.where(g1==1)
    if len(xs)==0:
        return 1e9
    xL=max(0,xs.min()-2)
    xR=min(381,xs.max()+2)
    a=obs[:,xL:xR+1]
    b=g1[:,xL:xR+1]
    if a.sum()==0 or b.sum()==0:
        return 1e9
    dt_b=distance_transform_edt(1-b)
    dt_a=distance_transform_edt(1-a)
    return (np.mean(dt_b[a==1])+np.mean(dt_a[b==1]))/2
# test prefix FortID{ vs variants to see discriminative power
for s in ["FortID{","FortIDx","FortIE{","GortID{","FortID}"]:
    print(s, f"{score_prefix(s):.3f}")
