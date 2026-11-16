import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, string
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
from scipy.ndimage import distance_transform_edt
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans-ExtraLight.ttf"
size=24
x0,y0=8,5
font=ImageFont.truetype(fp,size)
def render(s):
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=font,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=font,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
def score(s):
    g=life(render(s))
    ys,xs=np.where(g==1)
    if len(xs)==0:
        return 1e9
    xL=max(0,xs.min()-2)
    xR=min(381,xs.max()+2)
    a=obs[:,xL:xR+1]
    b=g[:,xL:xR+1]
    dt_b=distance_transform_edt(1-b)
    dt_a=distance_transform_edt(1-a)
    return (np.mean(dt_b[a==1])+np.mean(dt_a[b==1]))/2
charset=list(string.ascii_letters+string.digits+"_")
beams=["FortID{"]
# extend to length 25 (7+17+1, last is })
import time
for pos in range(17):
    cands=[]
    for b in beams:
        for ch in charset:
            s=b+ch
            cands.append((score(s),s))
    cands.sort()
    beams=[s for _,s in cands[:30]]
    print(f"pos {pos} best {cands[0][1]} {cands[0][0]:.3f} 5th {cands[4][1]} {cands[4][0]:.3f}", flush=True)
    # early stop if best ends with }? No, length fixed 25 (need final }).
# close with }
final=[]
for b in beams:
    s=b+"}"
    final.append((score(s),s))
final.sort()
print("=== FINAL TOP 5 ===")
for sc,s in final[:5]:
    print(f"{sc:.3f} {s}")
