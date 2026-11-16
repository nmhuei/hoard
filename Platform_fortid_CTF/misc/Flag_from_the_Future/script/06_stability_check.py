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
from scipy.signal import convolve2d
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    cond1=(n==3)
    cond2=(g==1)&(n==2)
    return (cond1|cond2).astype(np.uint8)
g1=life(obs)
g2=life(g1)
print("obs",int(obs.sum()),"g1",int(g1.sum()),"g2",int(g2.sum()))
print("obs->g1 changes",int(np.sum(obs!=g1)),"persist live",int(np.sum(obs&g1)))
print("g1->g2 changes",int(np.sum(g1!=g2)))
# still life detection: cells alive in obs,g1,g2
stable=np.sum(obs&g1&g2)
print("stable 3gen",int(stable))
