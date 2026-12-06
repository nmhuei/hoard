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
def render_full(s,fp,sz,x0=7,y0=5):
    f=ImageFont.truetype(fp,sz)
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=f,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=f,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
dummy="FortID{Test_gy123_ABC}"
for fn,sz in [("DejaVuSans.ttf",20),("DejaVuSans-ExtraLight.ttf",24),("DejaVuSansCondensed.ttf",22)]:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    g=render_full(dummy,fp,sz)
    g1=life(g)
    # crop to live bbox for viewing
    ys,xs=np.where(g1==1)
    y0,y1=ys.min(),ys.max()+1
    x0,x1=xs.min(),xs.max()+1
    crop=g1[max(0,y0-2):y1+2, max(0,x0-2):x1+2]
    Image.fromarray((crop*255).astype(np.uint8)).resize((crop.shape[1]*3,crop.shape[0]*6),Image.NEAREST).save(f"/tmp/dummy_{fn}_{sz}.png")
    print(fn,sz,"saved",crop.shape,"live",int(crop.sum()))
