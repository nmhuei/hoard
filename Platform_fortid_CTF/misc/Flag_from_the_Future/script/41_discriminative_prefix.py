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
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fonts=sorted(glob.glob(base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans*.ttf"))[:8]
variants=["FortID{","FortIDx","FortIE{","GortID{","FortID}","FortID["]
def render_at(s,fp,size,x0,y0):
    f=ImageFont.truetype(fp,size)
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=f,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=f,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
def score(s,fp,size,x0,y0):
    g=life(render_at(s,fp,size,x0,y0))
    ys,xs=np.where(g==1)
    if len(xs)==0:
        return 1e9
    xL=max(0,xs.min()-2)
    xR=min(381,xs.max()+2)
    a=obs[:,xL:xR+1]
    b=g[:,xL:xR+1]
    dt_b=distance_transform_edt(1-b)
    dt_a=distance_transform_edt(1-a)
    return (np.mean(dt_b[a==1])+np.mean(dt_a[b==1]))/2
for fp in fonts:
    name=os.path.basename(fp)
    for size in [20,22,24]:
        best=1e9
        bestpos=None
        # find best margins for correct prefix first? Actually need margins where correct wins. Search margins, check if correct beats mutants.
        for x0 in [6,7,8,9]:
            for y0 in [5,6,7,8]:
                sc0=score("FortID{",fp,size,x0,y0)
                # check mutants
                muts=[score(v,fp,size,x0,y0) for v in variants[1:]]
                if sc0<min(muts):
                    margin=sc0-min(muts)
                    print(f"WIN {name} {size} {(x0,y0)} correct {sc0:.3f} bestmut {min(muts):.3f} margin {margin:.3f}", flush=True)
                    best=min(best,sc0)
        # also print best correct score for this font/size (even if not win)
        # (to see overall)
print("done")
