import freetype
import numpy as np
import os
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
    c1=(n==3)
    c2=(g==1)&(n==2)
    return (c1|c2).astype(np.uint8)
def render_ft(text, fp, size, hint, x0=8, y0=5):
    face=freetype.Face(fp)
    face.set_pixel_sizes(0, size)
    asc=int(face.ascender/64)
    baseline=y0+asc
    # canvas 382x36
    canvas=np.zeros((36,382),dtype=np.uint8)
    x=x0
    for ch in text:
        flags=freetype.FT_LOAD_RENDER | (0 if hint else freetype.FT_LOAD_NO_HINTING)
        face.load_char(ch, flags)
        bmp=face.glyph.bitmap
        w,h=bmp.width,bmp.rows
        import numpy as _np
        buf=_np.array(bmp.buffer, dtype=_np.uint8).reshape((h,w)) if w*h>0 else _np.zeros((0,0),dtype=_np.uint8)
        bx=face.glyph.bitmap_left
        by=face.glyph.bitmap_top
        yy=baseline-by
        xx=x+bx
        if w>0 and h>0:
            biny=(buf>=128).astype(_np.uint8)
            # blit OR (max, since overlapping advances? No overlap for proportional? Use max)
            y1=max(0,yy); y2=min(36,yy+h)
            x1=max(0,xx); x2=min(382,xx+w)
            by1=max(0,-yy); by2=by1+(y2-y1)
            bx1=max(0,-xx); bx2=bx1+(x2-x1)
            canvas[y1:y2,x1:x2]=np.maximum(canvas[y1:y2,x1:x2], biny[by1:by2,bx1:bx2])
        x+=face.glyph.advance.x>>6
    return canvas
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=20
for hint in [True, False]:
    g=render_ft("FortID{",fp,size,hint)
    g1=life(g)
    sc=np.sum(obs[:,:130]!=g1[:,:130])/(130*36)
    print(f"hint={hint} Hamming {sc:.4f} prelive {int(g.sum())} nextlive {int(g1.sum())}")
