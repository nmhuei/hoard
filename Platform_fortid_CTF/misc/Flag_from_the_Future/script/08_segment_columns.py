import numpy as np
from PIL import Image
p="/home/light/Workspace/CTF/Platform_fortid_CTF/misc/Flag_from_the_Future/challenge/screenshot.png"
im=np.array(Image.open(p).convert("L"))
H,W=im.shape
ox,oy=6,0
nx,ny=382,36
obs=np.zeros((ny,nx),dtype=np.uint8)
for j,y in enumerate(range(oy+3, H-3, 8)):
    for i,x in enumerate(range(ox+3, W-3, 8)):
        obs[j,i]=1 if im[y-2:y+3, x-2:x+3].mean()>127 else 0
# column sums
colsum=obs.sum(axis=0)
# find empty columns
empty=np.where(colsum==0)[0]
print("empty cols count",len(empty))
# segments: runs of non-empty cols
segs=[]
in_seg=False
start=0
for x in range(nx):
    if colsum[x]>0 and not in_seg:
        start=x
        in_seg=True
    elif colsum[x]==0 and in_seg:
        segs.append((start,x-1))
        in_seg=False
if in_seg:
    segs.append((start,nx-1))
print("num segs",len(segs))
for i,(a,b) in enumerate(segs):
    seg=obs[:,a:b+1]
    print(f"seg {i}: x {a}-{b} w {b-a+1} live {int(seg.sum())}")
