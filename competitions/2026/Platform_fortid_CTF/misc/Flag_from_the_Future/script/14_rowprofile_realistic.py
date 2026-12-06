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
obs_rows=obs.sum(axis=1)
o_norm=obs_rows/(obs_rows.sum()+1e-9)
# realistic dummy: mixed case with descenders, digits, underscore, similar length ~21
dummies=["FortID{Test_123_gy}", "FortID{aB3_gyQx_9z}", "FortID{Erl1ng_gy_12}"]
fonts=sorted(glob.glob(os.path.expanduser("~/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/*.ttf")))
for dummy in dummies:
    print(f"== dummy {dummy} ==")
    results=[]
    for fp in fonts:
        name=os.path.basename(fp)
        for size in [20,24,26,28,32]:
            try:
                g=render(dummy, fp, size)
            except:
                continue
            g1=life(g)
            r1=g1.sum(axis=1)
            best=1e9
            for dy in range(-10,11):
                canvas=np.zeros(36)
                base_off=(36-g1.shape[0])//2
                for y in range(g1.shape[0]):
                    yy=y+base_off+dy
                    if 0<=yy<36:
                        canvas[yy]+=r1[y]
                if canvas.sum()==0:
                    continue
                c_norm=canvas/canvas.sum()
                score=np.sum((o_norm-c_norm)**2)
                if score<best:
                    best=score
            results.append((best,name,size))
    results.sort()
    for s,nm,sz in results[:5]:
        print(f"  {s:.5f} {nm} {sz}")
