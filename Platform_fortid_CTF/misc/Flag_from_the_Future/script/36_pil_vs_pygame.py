import numpy as np
from PIL import Image, ImageFont, ImageDraw
import pygame, os
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=20
text="FortID{"
# PIL
f=ImageFont.truetype(fp,size)
l,t,r,b=f.getbbox(text)
w,h=r-l,b-t
cv=Image.new("L",(w+10,h+10),0)
ImageDraw.Draw(cv).text((5-l,5-t),text,font=f,fill=255)
pil=np.array(cv)>=128
print("PIL shape",pil.shape,"live",int(pil.sum()))
# pygame
pygame.init()
pf=pygame.font.Font(fp,size)
surf=pf.render(text, True, (255,255,255),(0,0,0))
# surf is RGB, convert to L via red channel (white text on black)
arr=pygame.surfarray.array3d(surf)  # (W,H,3)
arr=np.transpose(arr,(1,0,2))  # (H,W,3)
gray=arr[:,:,0]  # red channel (white=255, black=0, antialiased gray)
pg=(gray>=128).astype(np.uint8)*1
# PIL pil is bool? Convert
pil_b=(pil>0).astype(np.uint8)
print("pygame shape",pg.shape,"live",int(pg.sum()))
# compare sizes differ (PIL includes 10px padding, pygame tight). Crop both to bbox for fair compare? Just compare live counts and visual?
Image.fromarray((pil_b*255).astype(np.uint8)).resize((pil_b.shape[1]*4,pil_b.shape[0]*4),Image.NEAREST).save("/tmp/pil_fort.png")
Image.fromarray((pg*255).astype(np.uint8)).resize((pg.shape[1]*4,pg.shape[0]*4),Image.NEAREST).save("/tmp/pg_fort.png")
print("saved")
