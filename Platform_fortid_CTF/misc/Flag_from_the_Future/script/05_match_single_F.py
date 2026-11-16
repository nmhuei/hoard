from PIL import Image, ImageFont, ImageDraw
import numpy as np, os, glob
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
    cond1=(n==3)
    cond2=(g==1)&(n==2)
    nxt=(cond1|cond2).astype(np.uint8)
    return nxt
def render_grid(text, fp, size):
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(text)
    w,h=r-l, b-t
    canvas=Image.new("L",(w+10,h+10),0)
    d=ImageDraw.Draw(canvas)
    d.text((5-l,5-t), text, font=f, fill=255)
    a=np.array(canvas)
    return (a>=128).astype(np.uint8)
fonts=sorted(glob.glob(os.path.expanduser("~/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/*.ttf")))
results=[]
for fp in fonts:
    name=os.path.basename(fp)
    for size in [16,18,20,22,24,28,32]:
        g=render_grid("F", fp, size)
        g1=life(g)
        ys,xs=np.where(g1==1)
        if len(xs)==0:
            continue
        y0,y1=ys.min(),ys.max()+1
        x0,x1=xs.min(),xs.max()+1
        pat=g1[max(0,y0-1):y1+1, max(0,x0-1):x1+1]
        best=1e9
        bestpos=None
        for dy in range(0,14):
            for dx in range(0,45):
                h,w=pat.shape
                if dy+h>obs.shape[0] or dx+w>obs.shape[1]:
                    continue
                sub=obs[dy:dy+h, dx:dx+w]
                score=np.sum(sub!=pat)/(h*w)
                if score<best:
                    best=score
                    bestpos=(dy,dx)
        results.append((best,name,size,pat.shape,bestpos))
results.sort()
for s,nm,sz,sh,pos in results[:25]:
    print(f"{s:.3f} {nm} {sz} pat{sh} pos{pos}")
