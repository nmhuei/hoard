import numpy as np
from PIL import Image
from scipy.ndimage import binary_closing, binary_dilation
p="/home/light/Workspace/CTF/Platform_fortid_CTF/misc/Flag_from_the_Future/challenge/screenshot.png"
im=np.array(Image.open(p).convert("L"))
H,W=im.shape
ox,oy=6,0
nx,ny=382,36
obs=np.zeros((ny,nx),dtype=np.uint8)
for j,y in enumerate(range(oy+3, H-3, 8)):
    for i,x in enumerate(range(ox+3, W-3, 8)):
        obs[j,i]=1 if im[y-2:y+3, x-2:x+3].mean()>127 else 0
ys,xs=np.where(obs==1)
y0,y1=ys.min(),ys.max()+1
x0,x1=xs.min(),xs.max()+1
crop=obs[max(0,y0-2):y1+2, max(0,x0-2):x1+2]
print("crop",crop.shape)
# closing with 3x3 to reconnect
closed=binary_closing(crop, structure=np.ones((3,3))).astype(np.uint8)
Image.fromarray((closed*255).astype(np.uint8)).resize((closed.shape[1]*4,closed.shape[0]*8),Image.NEAREST).save("/tmp/closed.png")
print("saved closed")
# also dilation
dil=binary_dilation(crop, structure=np.ones((2,2))).astype(np.uint8)
Image.fromarray((dil*255).astype(np.uint8)).resize((dil.shape[1]*4,dil.shape[0]*8),Image.NEAREST).save("/tmp/dil.png")
print("saved dil")
