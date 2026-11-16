import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, glob, string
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
def render_ch(ch, fp, size):
    f=ImageFont.truetype(fp, size)
    l,t,r,b=f.getbbox(ch)
    w,h=r-l,b-t
    cv=Image.new("L",(w+10,h+10),0)
    d=ImageDraw.Draw(cv)
    d.text((5-l,5-t),ch,font=f,fill=255)
    a=np.array(cv)
    return (a>=128).astype(np.uint8)
def crop_pat(g):
    ys,xs=np.where(g==1)
    if len(xs)==0:
        return g
    y0,y1=ys.min(),ys.max()+1
    x0,x1=xs.min(),xs.max()+1
    return g[max(0,y0-1):y1+1, max(0,x0-1):x1+1]
# segments as before
colsum=obs.sum(axis=0)
segs=[]
in_seg=False
start=0
for x in range(nx):
    if colsum[x]>0 and not in_seg:
        start=x
        in_seg=True
    elif colsum[x]==0 and in_seg:
        segs.append((start,x-1))
        in_seg=False
if in_seg:
    segs.append((start,nx-1))
print("segs",len(segs))
# charset: flag-like
base_cs="FortID{}_"
base_cs+=string.ascii_letters+string.digits+"_-.!?"
charset=base_cs
# dedupe preserve order
seen=set()
cs=[]
for c in charset:
    if c not in seen:
        seen.add(c)
        cs.append(c)
print("charset len",len(cs))
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
# precompute templates for one font/size
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans.ttf"
size=20
tmpl={}
for ch in cs:
    try:
        g=render_ch(ch, fp, size)
        g1=crop_pat(life(g))
        tmpl[ch]=g1
    except Exception as e:
        pass
# match each seg
for idx,(a,b) in enumerate(segs[:12]):
    seg=obs[:,a:b+1]
    segc=crop_pat(seg)
    best=[]
    for ch,g1 in tmpl.items():
        # compare with size mismatch penalty: pad to same size? Use Hamming on overlapping bbox?
        # simplest: resize? No - require exact shape match? Shapes differ due to rasterizer.
        # Allow shapes to differ: compute normalized Hamming on union bbox centered?
        h1,w1=segc.shape
        h2,w2=g1.shape
        # pad both to max
        Hm=max(h1,h2)
        Wm=max(w1,w2)
        import numpy as _np
        A=_np.zeros((Hm,Wm),dtype=_np.uint8)
        B=_np.zeros((Hm,Wm),dtype=_np.uint8)
        A[:h1,:w1]=segc
        B[:h2,:w2]=g1
        # try small shifts +-1
        bscore=1e9
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                # shift B
                Bs=_np.roll(_np.roll(B,dy,axis=0),dx,axis=1)
                # zero rolled-in? ignore, small
                sc=_np.sum(A!=Bs)/(Hm*Wm)
                if sc<bscore:
                    bscore=sc
        best.append((bscore,ch,g1.shape,segc.shape))
    best.sort()
    top=" ".join([f"{c}:{s:.2f}" for s,c,_,_ in best[:5]])
    print(f"seg{idx} x{a}-{b} segshape{segc.shape} top {top}")
