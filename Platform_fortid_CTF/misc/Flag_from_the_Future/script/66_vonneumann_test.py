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
def life_vn(g,B,S):
    # von Neumann: 4 orthogonal neighbors (no diagonals, no center)
    n=np.zeros_like(g,dtype=int)
    n[1:,:]+=g[:-1,:]  # up? Actually n[y,x] = g[y-1,x] + g[y+1,x] + g[y,x-1] + g[y,x+1]
    n[:-1,:]+=g[1:,:]
    n[:,1:]+=g[:,:-1]
    n[:,:-1]+=g[:,1:]
    birth=np.zeros_like(g,dtype=bool)
    for b in B:
        birth|=(n==b)
    surv=np.zeros_like(g,dtype=bool)
    for s in S:
        surv|=(n==s)
    surv&=(g==1)
    return (birth|surv).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=22
font=ImageFont.truetype(fp,size)
def render_at(s,x0,y0):
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=font,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=font,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
for (B,S) in [([3],[2,3]),([3],[2]),([2],[2,3]),([3,4],[2,3])]:
    best=1e9
    bestpos=None
    for x0 in [6,7,8,9]:
        for y0 in [4,5,6,7]:
            g=life_vn(render_at("FortID{",x0,y0),B,S)
            sc=np.sum(obs[:,:130]!=g[:,:130])/(130*36)
            if sc<best:
                best=sc
                bestpos=(x0,y0)
    print(f"VN B{B} S{S} best {best:.4f} {bestpos}", flush=True)
