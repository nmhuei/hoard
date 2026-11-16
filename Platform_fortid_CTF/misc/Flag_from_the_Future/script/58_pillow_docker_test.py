import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os
# observed grid (hardcode extraction to avoid PIL dependency for extraction? Need PIL for extraction? Extraction uses screenshot PNG -> grid via threshold, no font. Good, no Pillow font needed for extraction (just image open, which Pillow does, but any version opens PNG same). Good.
p="/challenge/screenshot.png"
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
import PIL
print("Pillow",PIL.__version__)
fp="/fonts/DejaVuSans.ttf"
size=20
font=ImageFont.truetype(fp,size)
def render_at(s,x0,y0):
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=font,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=font,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
best=1e9
bestpos=None
for x0 in [6,7,8,9]:
    for y0 in [4,5,6,7]:
        g=life(render_at("FortID{",x0,y0))
        sc=np.sum(obs[:,:130]!=g[:,:130])/(130*36)
        if sc<best:
            best=sc
            bestpos=(x0,y0)
print(f"best Hamming {best:.4f} {bestpos}")
