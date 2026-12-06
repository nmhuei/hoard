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
# PIL (tight bbox +10 padding, as before)
f=ImageFont.truetype(fp,size)
l,t,r,b=f.getbbox(text)
w,h=r-l,b-t
cv=Image.new("L",(w+10,h+10),0)
ImageDraw.Draw(cv).text((5-l,5-t),text,font=f,fill=255)
pil=(np.array(cv)>=128).astype(np.uint8)
# pygame (tight, no padding)
pygame.init()
pf=pygame.font.Font(fp,size)
surf=pf.render(text, True, (255,255,255),(0,0,0))
arr=pygame.surfarray.array3d(surf)
arr=np.transpose(arr,(1,0,2))
pg=(arr[:,:,0]>=128).astype(np.uint8)
print("pil",pil.shape,"pg",pg.shape)
# pad pg to pil size for comparison (center? PIL has 5px padding each side, pygame tight. To align, place pg at (5,5) in pil-sized canvas? PIL text at (5-l,5-t) with bbox offset, pygame at (0,0) tight. Alignment complex. Simpler: crop both to bbox and compare shapes? PIL cropped (remove padding) vs pygame?
# Crop PIL to bbox (remove 5px padding): PIL text bbox at (5,5) size (h,w) = (18,73)? Actually pil shape (28,83), padding 5 each side, so text at [5:5+18, 5:5+73] = [5:23,5:78]. Crop to that.
piltight=pil[5:5+(b-t),5:5+(r-l)]
print("piltight",piltight.shape,"live",int(piltight.sum()))
print("pg live",int(pg.sum()))
# pad both to same size for Hamming (max)
Hm=max(piltight.shape[0],pg.shape[0])
Wm=max(piltight.shape[1],pg.shape[1])
A=np.zeros((Hm,Wm),dtype=np.uint8)
B=np.zeros((Hm,Wm),dtype=np.uint8)
A[:piltight.shape[0],:piltight.shape[1]]=piltight
B[:pg.shape[0],:pg.shape[1]]=pg
print("pre Hamming",int(np.sum(A!=B)),"total",A.size,"frac",float(np.sum(A!=B))/A.size)
# life-next Hamming (with best shift +-1? No shift, same alignment as above (top-left aligned). Glyph tops should align (both tight tops). Good.
A1=life(A)
B1=life(B)
print("next Hamming",int(np.sum(A1!=B1)),"total",A1.size,"frac",float(np.sum(A1!=B1))/A1.size)
