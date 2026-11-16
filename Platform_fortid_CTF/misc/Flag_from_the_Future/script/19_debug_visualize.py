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
def save_grid(g, path, scale=4):
    img=(g*255).astype(np.uint8)
    Image.fromarray(img).resize((g.shape[1]*scale,g.shape[0]*scale),Image.NEAREST).save(path)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
# observed left crop
save_grid(obs[0:36,0:80], base+"/obs_left.png")
print("saved obs_left", obs[0:36,0:80].shape)
# render FortID{ in a few fonts/sizes, life, save
for fp_name,size in [("DejaVuSans.ttf",20),("DejaVuSans.ttf",24),("DejaVuSansMono.ttf",20),("DejaVuSerif.ttf",20)]:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fp_name}"
    g=render("FortID{",fp,size)
    save_grid(g, base+f"/pre_{fp_name}_{size}.png")
    g1=life(g)
    save_grid(g1, base+f"/next_{fp_name}_{size}.png")
    print(fp_name,size,"pre",g.shape,"live",int(g.sum()),"next live",int(g1.sum()))
