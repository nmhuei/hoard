import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, string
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
def render(ch, fp, size):
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(ch)
    w,h=r-l,b-t
    cv=Image.new("L",(w+10,h+10),0)
    d=ImageDraw.Draw(cv)
    d.text((5-l,5-t),ch,font=f,fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def crop(g):
    ys,xs=np.where(g==1)
    if len(xs)==0:
        return g
    return g[max(0,ys.min()-1):ys.max()+2, max(0,xs.min()-1):xs.max()+2]
colsum=obs.sum(axis=0)
segs=[]
in_seg=False
for x in range(nx):
    if colsum[x]>0 and not in_seg:
        start=x
        in_seg=True
    elif colsum[x]==0 and in_seg:
        segs.append((start,x-1))
        in_seg=False
if in_seg:
    segs.append((start,nx-1))
print("nsegs",len(segs))
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans-ExtraLight.ttf"
size=26
cs=list("FortID{}")+list(string.ascii_letters+string.digits+"_-.!?")
# dedupe
seen=set()
charset=[]
for c in cs:
    if c not in seen:
        seen.add(c)
        charset.append(c)
tmpl={}
for ch in charset:
    try:
        tmpl[ch]=crop(life(render(ch,fp,size)))
    except:
        pass
for idx,(a,b) in enumerate(segs):
    seg=crop(obs[:,a:b+1])
    best=[]
    for ch,g1 in tmpl.items():
        h1,w1=seg.shape
        h2,w2=g1.shape
        Hm=max(h1,h2)
        Wm=max(w1,w2)
        A=np.zeros((Hm,Wm),dtype=np.uint8)
        B=np.zeros((Hm,Wm),dtype=np.uint8)
        A[:h1,:w1]=seg
        B[:h2,:w2]=g1
        bs=1e9
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                Bs=np.roll(np.roll(B,dy,axis=0),dx,axis=1)
                sc=np.sum(A!=Bs)/(Hm*Wm)
                if sc<bs:
                    bs=sc
        best.append((bs,ch))
    best.sort()
    top=" ".join([f"{c}:{s:.2f}" for s,c in best[:4]])
    print(f"seg{idx} x{a}-{b} shape{seg.shape} top {top}")
