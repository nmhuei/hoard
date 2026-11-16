from PIL import ImageFont
import os, glob
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
for fn in ["DejaVuSans.ttf","DejaVuSansMono.ttf","DejaVuSerif.ttf"]:
    fp=base+f"/dejavu-fonts-ttf-2.37/ttf/{fn}"
    for sz in [20,24,32]:
        f=ImageFont.truetype(fp,sz)
        widths={}
        for ch in "FortID{":
            l,t,r,b=f.getbbox(ch)
            widths[ch]=r-l
        print(fn,sz,widths)
