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
def run_rule(g,B,S,steps):
    for _ in range(steps):
        n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
        b=np.zeros_like(g,dtype=bool)
        for x in B:
            b|=(n==x)
        s=np.zeros_like(g,dtype=bool)
        for x in S:
            s|=(n==x)
        s&=(g==1)
        g=(b|s).astype(np.uint8)
    return g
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
cands=[("DejaVuSans.ttf",20),("DejaVuSans-ExtraLight.ttf",20),("DejaVuSansCondensed-BoldOblique.ttf",18)]
prefix="FortID{"
for fn,sz in cands:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    for (B,S) in [([3],[2,3]),([2],[]),([3,6],[2,3])]:
        for steps in [1,2,3]:
            best=1e9
            bestpos=None
            for x0 in [5,6,7,8,9]:
                for y0 in [3,4,5,6,7]:
                    g=render_at(prefix,fp,sz,x0,y0)
                    gN=run_rule(g,B,S,steps)
                    sc=np.sum(obs[:,:150]!=gN[:,:150])/(150*36)
                    if sc<best:
                        best=sc
                        bestpos=(x0,y0)
            print(f"{fn} {sz} B{B} S{S} steps{steps} best {best:.4f} {bestpos}", flush=True)
