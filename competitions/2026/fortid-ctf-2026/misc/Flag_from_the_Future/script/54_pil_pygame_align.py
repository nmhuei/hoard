import numpy as np
from PIL import Image, ImageFont, ImageDraw
import pygame, os
from scipy.signal import convolve2d
def life(g):
    n=convolve2d(g, np.ones((3,3)), mode="same", boundary="fill", fillvalue=0)-g
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=20
text="FortID{"
f=ImageFont.truetype(fp,size)
l,t,r,b=f.getbbox(text)
w,h=r-l,b-t
cv=Image.new("L",(w+10,h+10),0)
ImageDraw.Draw(cv).text((5-l,5-t),text,font=f,fill=255)
pil=(np.array(cv)>=128).astype(np.uint8)
pygame.init()
pf=pygame.font.Font(fp,size)
surf=pf.render(text, True, (255,255,255),(0,0,0))
arr=pygame.surfarray.array3d(surf)
arr=np.transpose(arr,(1,0,2))
pg=(arr[:,:,0]>=128).astype(np.uint8)
# pad both to large canvas for shift search (baseline alignment via Hamming)
Hm=40
Wm=100
A=np.zeros((Hm,Wm),dtype=np.uint8)
B=np.zeros((Hm,Wm),dtype=np.uint8)
# place pil centered? PIL has padding, pg tight. To allow shift, place both at (10,10) then search shifts for B?
A[10:10+pil.shape[0],10:10+pil.shape[1]]=pil
B0=np.zeros((Hm,Wm),dtype=np.uint8)
B0[10:10+pg.shape[0],10:10+pg.shape[1]]=pg
best=1e9
bestd=None
for dy in range(-8,9):
    for dx in range(-8,9):
        Bs=np.roll(np.roll(B0,dy,axis=0),dx,axis=1)
        sc=np.sum(A!=Bs)/A.size
        if sc<best:
            best=sc
            bestd=(dy,dx)
print(f"pre best Hamming {best:.4f} shift {bestd}")
# life-next with same shift? Life is translation-equivariant (with zero border, shifting predecessor shifts successor equally, except border effects). To compare successors fairly, shift predecessors to align, then run life, then compare (no additional shift, since successors shift equally).
# Use best shift for B0 to align to A, then life both, compare.
dy,dx=bestd
B_aligned=np.roll(np.roll(B0,dy,axis=0),dx,axis=1)
A1=life(A)
B1=life(B_aligned)
print(f"next Hamming {np.sum(A1!=B1)/A1.size:.4f}")
