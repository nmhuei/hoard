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
# groups by gap>=3
segs=[(6,7),(9,17),(29,30),(33,39),(45,48),(60,60),(65,75),(77,79),(82,83),(85,90),(101,115),(118,122),(126,147),(154,154),(156,158),(161,191),(193,219),(232,236),(239,245),(247,259),(261,262),(267,275),(277,294),(296,317),(326,333),(344,345),(348,349),(351,354),(358,360),(364,372),(374,376)]
groups=[]
cur=[segs[0]]
for i in range(len(segs)-1):
    gap=segs[i+1][0]-segs[i][1]-1
    if gap<=2:
        cur.append(segs[i+1])
    else:
        groups.append(cur)
        cur=[segs[i+1]]
groups.append(cur)
print("ngroups",len(groups))
for gi,g in enumerate(groups):
    x0=g[0][0]
    x1=g[-1][1]
    w=x1-x0+1
    live=int(obs[:,x0:x1+1].sum())
    print(f"G{gi}: segs {len(g)} x{x0}-{x1} w{w} live{live}")
# save grouped image with red separators? Just save groups as separate images for first 6 groups
for gi,g in enumerate(groups[:8]):
    x0=g[0][0]
    x1=g[-1][1]
    # pad 2
    x0=max(0,x0-2)
    x1=min(nx-1,x1+2)
    crop=obs[:,x0:x1+1]
    # crop vertically to content?
    img=(crop*255).astype(np.uint8)
    Image.fromarray(img).resize((crop.shape[1]*6,crop.shape[0]*6),Image.NEAREST).save(f"/tmp/grp{gi}.png")
print("saved")
