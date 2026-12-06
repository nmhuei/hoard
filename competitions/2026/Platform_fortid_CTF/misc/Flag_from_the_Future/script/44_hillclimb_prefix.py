import numpy as np
from PIL import Image, ImageFont, ImageDraw
import os, random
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
base=os.path.expanduser("~/Downloads/claude-scratch/flagfuture")
fp=base+"/dejavu-fonts-ttf-2.37/ttf/DejaVuSans-ExtraLight.ttf"
size=24
x0,y0=8,5
font=ImageFont.truetype(fp,size)
def render(s):
    cv=Image.new("L",(382,36),0)
    d=ImageDraw.Draw(cv)
    try:
        d.text((x0,y0),s,font=font,fill=255,anchor="lt")
    except:
        d.text((x0,y0),s,font=font,fill=255)
    return (np.array(cv)>=128).astype(np.uint8)
# prefix region: x 0..130 (covers FortID{ width ~110 + margins), full height
X0,X1=0,130
pre=render("FortID{")
# hill climb on pre[:,X0:X1] to match obs[:,X0:X1] successor? Actually successor of full pre (382 wide) vs obs full? But pre beyond X1 (right side, containing unknown suffix) affects successor in X0..X1 region via 1-cell border (right edge). To avoid suffix influence, restrict scoring to X0..X1-2 (exclude 2 rightmost cols where suffix bleeds)? Simpler: score full 382, but pre right side (X1..381) is empty in our guess (since we only rendered prefix, right side empty), while true predecessor right side has suffix live (which affects successor in X1-1..X1+1 border via neighbors). To avoid border effects, score only X0..X1-3 (3 cols margin from guess right edge). Good.
SX0,SX1=0,120
def score_pre(p):
    s=life(p)
    return np.sum(s[:,SX0:SX1+1]!=obs[:,SX0:SX1+1])
cur=pre.copy()
best=score_pre(cur)
print(f"init mismatches {best}")
# hill climb: try flipping each pixel in region x X0..X1+2 (predecessor region affecting scored successor region X0..X1 via 1-neighbor; predecessor x up to X1+1 affects successor X1 via neighbors (X1+1 neighbors X1). Include +1.
import time
start=time.time()
for it in range(300):
    # find best single flip (brute force over ~130*36=4680 pixels, each requires life recompute (382*36 conv, ~14k cells) – 4680*300=1.4M life sims, each ~0.5ms (scipy conv) → 700s, too slow. Optimize: only try flipping pixels near mismatched successor cells (predecessor 3x3 neighborhoods of mismatched successor cells). Mismatched successor cells ~400 (7% of 130*36=4680 → 300 mismatches). Each mismatch involves 9 predecessor cells → ~2700 candidates (vs 4680 full, similar). Still slow (300*2700=810k life sims).
    # Faster: batch evaluation via numpy? Or use Python loops? Let's do greedy with random sampling for demo (flip 200 random pixels per iter, keep best).
    # For now, do 50 iters of random flips to see if score improves (proof of concept).
    if it>=50:
        break
    # pick random pixel in pre region
    y=random.randint(0,35)
    x=random.randint(X0,X1+2)
    cur[y,x]^=1
    sc=score_pre(cur)
    if sc<best:
        best=sc
        print(f"iter {it} flip ({y},{x}) new best {best}")
    else:
        cur[y,x]^=1  # revert
    if best==0:
        break
print(f"final best {best} time {time.time()-start:.1f}s")
# save hill-climbed predecessor region as image
Image.fromarray((cur[:,X0:X1+1]*255).astype(np.uint8)).resize(((X1-X0+1)*4,36*4),Image.NEAREST).save("/tmp/hill_pre.png")
print("saved")
