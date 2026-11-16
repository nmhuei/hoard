from PIL import Image, ImageFont, ImageDraw
import os
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=20
text="FortID{"
for mode in ["L", "1"]:
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(text)
    w,h=r-l,b-t
    if mode=="L":
        cv=Image.new("L",(w+10,h+10),0)
        d=ImageDraw.Draw(cv)
        d.text((5-l,5-t),text,font=f,fill=255)
        import numpy as np
        a=np.array(cv)
        g=(a>=128).astype(int)
    else:
        cv=Image.new("1",(w+10,h+10),0)
        d=ImageDraw.Draw(cv)
        d.text((5-l,5-t),text,font=f,fill=1)
        import numpy as np
        a=np.array(cv).astype(int)
        g=a
    print(mode, "live", int(g.sum()), "shape", g.shape)
    # diff?
import numpy as np
# compare
f=ImageFont.truetype(fp, size)
l,t,r,b=f.getbbox(text)
w,h=r-l,b-t
cvL=Image.new("L",(w+10,h+10),0)
ImageDraw.Draw(cvL).text((5-l,5-t),text,font=f,fill=255)
gL=(np.array(cvL)>=128).astype(int)
cv1=Image.new("1",(w+10,h+10),0)
ImageDraw.Draw(cv1).text((5-l,5-t),text,font=f,fill=1)
g1=np.array(cv1).astype(int)
print("diff L vs 1:", int(np.sum(gL!=g1)), "total", gL.size)
