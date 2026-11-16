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
def save(g, path):
    Image.fromarray((g*255).astype(np.uint8)).resize((g.shape[1]*4,g.shape[0]*4),Image.NEAREST).save(path)
for fn,sz in [("DejaVuSans-ExtraLight.ttf",20),("DejaVuSans-ExtraLight.ttf",24),("DejaVuSansMono.ttf",20),("DejaVuSerif.ttf",24)]:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    g=render("FortID{",fp,sz)
    save(life(g), base+f"/thin_next_{fn}_{sz}.png")
    print(fn,sz,"done")
