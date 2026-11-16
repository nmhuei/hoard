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
def life_rule(g, B, S):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    birth=np.zeros_like(g,dtype=bool)
    for b in B:
        birth|=(n==b)
    surv=np.zeros_like(g,dtype=bool)
    for s in S:
        surv|=(n==s)
    surv&=(g==1)
    return (birth|surv).astype(np.uint8)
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
    y0,y1=ys.min(),ys.max()+1
    x0,x1=xs.min(),xs.max()+1
    return g[max(0,y0-1):y1+1, max(0,x0-1):x1+1]
rules={"Conway":([3],[2,3]),"HighLife":([3,6],[2,3]),"Seeds":([2],[]),"DayNight":([3,6,7,8],[3,4,6,7,8]),"Maze":([3],[1,2,3,4,5])}
fonts=sorted(glob.glob(os.path.expanduser("~/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/*.ttf")))
prefix="FortID{"
for rn,(B,S) in rules.items():
    results=[]
    for fp in fonts:
        name=os.path.basename(fp)
        for size in [20,24,32]:
            g=render(prefix, fp, size)
            g1=crop(life_rule(g,B,S))
            best=1e9
            for dy in range(0,12):
                for dx in range(0,80):
                    h,w=g1.shape
                    if dy+h>obs.shape[0] or dx+w>obs.shape[1]:
                        continue
                    sub=obs[dy:dy+h, dx:dx+w]
                    sc=np.sum(sub!=g1)/(h*w)
                    if sc<best:
                        best=sc
            results.append((best,name,size))
    results.sort()
    print(f"== {rn} B{B} S{S} top3 ==")
    for s,nm,sz in results[:3]:
        print(f"  {s:.3f} {nm} {sz}")
