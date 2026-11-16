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
# small crop: y 8..28 (20 rows), x 10..30 (20 cols) - first char area
y0,y1=8,28
x0,x1=10,30
crop=obs[y0:y1, x0:x1]
print("crop",crop.shape,"live",int(crop.sum()))
for row in crop:
    print(''.join('#' if v else '.' for v in row))
np.save("/tmp/crop.npy", crop)
