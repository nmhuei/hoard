import numpy as np
from PIL import Image
p="/home/light/Workspace/CTF/Platform_fortid_CTF/misc/Flag_from_the_Future/challenge/screenshot.png"
orig=np.array(Image.open(p).convert("L"))
H,W=orig.shape
ox,oy=6,0
nx,ny=382,36
obs=np.zeros((ny,nx),dtype=np.uint8)
for j,y in enumerate(range(oy+3, H-3, 8)):
    for i,x in enumerate(range(ox+3, W-3, 8)):
        obs[j,i]=1 if orig[y-2:y+3, x-2:x+3].mean()>127 else 0
# re-render: 8px pitch, 6px white (203), 2px black (0)
scale=8
cell=6
rr=np.zeros((ny*scale, nx*scale),dtype=np.uint8)
for y in range(ny):
    for x in range(nx):
        if obs[y,x]:
            # center 6x6 white at offset+1?
            # our sampling assumed cell at ox+... need to reconstruct alignment
            # place 6x6 at (y*8+1 : y*8+7, x*8+1 : x*8+7) plus global offset?
            rr[y*scale+1:y*scale+7, x*scale+1:x*scale+7]=203
# crop to orig size and compare
print("orig",orig.shape,"rerender",rr.shape)
# orig is 288x3062, rr is 288x3056 (36*8=288, 382*8=3056) - width diff 6!
print("width diff",W-rr.shape[1])
# compare overlapping region (offset ox=6?)
# orig width 3062, rr 3056. Align rr at x=6?
diff=np.zeros_like(orig,dtype=int)
# place rr into canvas at x=6?
canvas=np.zeros_like(orig)
canvas[:,6:6+3056]=rr[:, :3056] if 6+3056<=W else rr[:,:W-6]
mismatch=np.sum((orig>127)!=(canvas>127))
print("mismatch pixels",int(mismatch),"total",orig.size)
Image.fromarray(canvas.astype(np.uint8)).save("/tmp/rerender.png")
print("saved")
