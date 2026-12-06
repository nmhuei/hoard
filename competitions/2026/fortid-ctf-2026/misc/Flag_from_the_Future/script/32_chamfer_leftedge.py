import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, glob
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
def chamfer(a,b):
    if a.sum()==0 or b.sum()==0:
        return 1e9
    dt_b=distance_transform_edt(1-b)
    dt_a=distance_transform_edt(1-a)
    return (np.mean(dt_b[a==1])+np.mean(dt_a[b==1]))/2
fonts=sorted(glob.glob(os.path.expanduser("~/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/*.ttf")))
prefix="FortID{"
results=[]
for fp in fonts:
    name=os.path.basename(fp)
    for size in [18,20,22,24]:
        g=crop(life(render(prefix,fp,size)))
        best=1e9
        bestpos=None
        for dy in range(0,12):
            for dx in range(0,16):
                h,w=g.shape
                if dy+h>obs.shape[0] or dx+w>obs.shape[1]:
                    continue
                sub=obs[dy:dy+h, dx:dx+w]
                sc=chamfer(sub,g)
                if sc<best:
                    best=sc
                    bestpos=(dy,dx)
        results.append((best,name,size,bestpos))
        print(f"{name} {size} {best:.3f} {bestpos}", flush=True)
results.sort()
print("=== TOP LEFT ===")
for s,nm,sz,pos in results[:10]:
    print(f"{s:.3f} {nm} {sz} {pos}")
