import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
from scipy.signal import convolve2d
def rule(g,B,S):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    b=np.zeros_like(g,dtype=bool)
    for x in B:
        b|=(n==x)
    s=np.zeros_like(g,dtype=bool)
    for x in S:
        s|=(n==x)
    s&=(g==1)
    return (b|s).astype(np.uint8)
def render(t,fp,sz):
    f=ImageFont.truetype(fp,sz)
    l,tt,r,b=f.getbbox(t)
    w,h=r-l,b-tt
    cv=Image.new("L",(w+10,h+10),0)
    ImageDraw.Draw(cv).text((5-l,5-tt),t,font=f,fill=255)
    import numpy as np
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def save(g,p):
    Image.fromarray((g*255).astype(np.uint8)).resize((g.shape[1]*4,g.shape[0]*4),Image.NEAREST).save(p)
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
g=render("FortID{",fp,32)
save(rule(g,[2],[]), base+"/seeds_Sans32.png")
save(rule(g,[3],[2,3]), base+"/conway_Sans32.png")
print("done")
