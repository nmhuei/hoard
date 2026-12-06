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
def render_at(text, fp, size, x0, y0, W=382, H=36):
    f=ImageFont.truetype(fp, size)
    # render text at (x0,y0) in cell coords? Need pixel-perfect: 1 cell =1 pixel in predecessor
    # Create canvas W x H (cells as pixels)
    cv=Image.new("L",(W,H),0)
    d=ImageDraw.Draw(cv)
    # PIL text at pixel (x0,y0) with anchor top-left? Use anchor "lt" with getbbox?
    # To place tightly, use xy=(x0,y0) with anchor "lt" (left-top of bbox? Actually default anchor is baseline. Use anchor="lt" for left-top).
    try:
        d.text((x0,y0), text, font=f, fill=255, anchor="lt")
    except:
        d.text((x0,y0), text, font=f, fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fonts=sorted(glob.glob(base+"/dejavu-fonts-ttf-2.37/ttf/*.ttf"))
prefix="FortID{"
# try margins x0 5..9, y0 3..7 for a few fonts/sizes to find best margin+font/size
cands=[("DejaVuSans.ttf",20),("DejaVuSans-ExtraLight.ttf",20),("DejaVuSansCondensed.ttf",20),("DejaVuSansMono.ttf",20)]
best_all=(1e9,None)
for fn,sz in cands:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    for x0 in [5,6,7,8]:
        for y0 in [3,4,5,6]:
            g=render_at(prefix,fp,sz,x0,y0)
            g1=life(g)
            # compare only left region where prefix lives? Prefix width ~100px, so compare x 0..150, all y
            # to avoid penalizing empty right side (which matches, since both empty there - good, includes in score, dilutes differences)
            # Use full grid Hamming normalized by total cells? Empty right side matches (both dead), diluting score differences between fonts.
            # Better compare left 150 cols only.
            sub_o=obs[:,:150]
            sub_p=g1[:,:150]
            sc=np.sum(sub_o!=sub_p)/(150*36)
            if sc<best_all[0]:
                best_all=(sc,(fn,sz,x0,y0))
    print(f"{fn} {sz} done")
print("best",best_all)
