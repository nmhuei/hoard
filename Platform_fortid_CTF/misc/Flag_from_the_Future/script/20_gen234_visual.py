import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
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
def save(g, path, scale=4):
    Image.fromarray((g*255).astype(np.uint8)).resize((g.shape[1]*scale,g.shape[0]*scale),Image.NEAREST).save(path)
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
for size in [20,24]:
    g=render("FortID{",fp,size)
    g1=life(g)
    g2=life(g1)
    g3=life(g2)
    g4=life(g3)
    save(g2, base+f"/next2_Sans_{size}.png")
    save(g3, base+f"/next3_Sans_{size}.png")
    save(g4, base+f"/next4_Sans_{size}.png")
    print(size, "live", int(g.sum()), int(g1.sum()), int(g2.sum()), int(g3.sum()), int(g4.sum()))
