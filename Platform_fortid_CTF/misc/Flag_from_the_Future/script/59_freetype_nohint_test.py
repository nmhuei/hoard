import freetype
import numpy as np
import os
fp=os.path.expanduser("~/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf")
size=20
text="FortID{"
for hint in [True, False]:
    face=freetype.Face(fp)
    face.set_pixel_sizes(0, size)
    # pen position
    x_pen=0
    # bitmap canvas: need advances + bearings. Render each glyph, blit to canvas.
    # Get string width/height via bbox? Use face ascender/descender for canvas height.
    # Canvas: width = sum advances + padding, height = ascender-descender + padding.
    asc=int(face.ascender/64)
    desc=int(face.descender/64)
    H=asc-desc+10
    # widths
    widths=[]
    for ch in text:
        face.load_char(ch, freetype.FT_LOAD_RENDER | (0 if hint else freetype.FT_LOAD_NO_HINTING))
        # Actually load_char with render renders bitmap; to get advances without render, use load_char without render? For simplicity, load with render and accumulate.
        widths.append(face.glyph.advance.x>>6)
    W=sum(widths)+10
    canvas=np.zeros((H,W),dtype=np.uint8)
    x=5
    y0=5-0  # top? Baseline at 5+asc?
    baseline=5+asc
    for ch in text:
        flags=freetype.FT_LOAD_RENDER | (0 if hint else freetype.FT_LOAD_NO_HINTING)
        face.load_char(ch, flags)
        bmp=face.glyph.bitmap
        w,h=bmp.width,bmp.rows
        buf=np.array(bmp.buffer, dtype=np.uint8).reshape((h,w)) if w*h>0 else np.zeros((0,0),dtype=np.uint8)
        bx=face.glyph.bitmap_left
        by=face.glyph.bitmap_top
        # blit: canvas y = baseline - by, x = x + bx
        yy=baseline-by
        xx=x+bx
        if w>0 and h>0:
            # clip
            y1=max(0,yy)
            y2=min(H,yy+h)
            x1=max(0,xx)
            x2=min(W,xx+w)
            by1=max(0,-yy)
            by2=by1+(y2-y1)
            bx1=max(0,-xx)
            bx2=bx1+(x2-x1)
            canvas[y1:y2,x1:x2]=np.maximum(canvas[y1:y2,x1:x2], buf[by1:by2,bx1:bx2])
        x+=face.glyph.advance.x>>6
    binary=(canvas>=128).astype(np.uint8)
    print(f"hint={hint} canvas {canvas.shape} live {int(binary.sum())}")
    # save?
    from PIL import Image
    Image.fromarray((binary*255).astype(np.uint8)).resize((binary.shape[1]*4,binary.shape[0]*4),Image.NEAREST).save(f"/tmp/ft_{'hint' if hint else 'nohint'}.png")
print("saved")
