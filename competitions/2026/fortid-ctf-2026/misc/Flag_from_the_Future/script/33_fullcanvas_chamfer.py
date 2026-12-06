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
def chamfer_full(a,b):
    # a,b same shape (36,382). Compute symmetric mean distance over live cells in left 150 cols only (prefix region), to avoid penalizing missing inner flag (right side).
    # Mask left 150 cols
    mask=np.zeros_like(a,dtype=bool)
    mask[:,:150]=True
    aL=a&mask
    bL=b&mask
    if aL.sum()==0 or bL.sum()==0:
        return 1e9
    dt_b=distance_transform_edt(1-bL)
    dt_a=distance_transform_edt(1-aL)
    return (np.mean(dt_b[aL==1])+np.mean(dt_a[bL==1]))/2
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fonts=sorted(glob.glob(base+"/dejavu-fonts-ttf-2.37/ttf/*.ttf"))
prefix="FortID{"
results=[]
for fp in fonts:
    name=os.path.basename(fp)
    for size in [18,20,22,24,26]:
        best=1e9
        bestpos=None
        for x0 in [5,6,7,8,9]:
            for y0 in [3,4,5,6,7]:
                g=render_at(prefix,fp,size,x0,y0)
                g1=life(g)
                sc=chamfer_full(obs,g1)
                if sc<best:
                    best=sc
                    bestpos=(x0,y0)
        results.append((best,name,size,bestpos))
        print(f"{name} {size} {best:.3f} {bestpos}", flush=True)
results.sort()
print("=== TOP ===")
for s,nm,sz,pos in results[:10]:
    print(f"{s:.3f} {nm} {sz} {pos}")
