import numpy as np
from PIL import Image
import itertools
p="/home/light/Workspace/CTF/Platform_fortid_CTF/misc/Flag_from_the_Future/challenge/screenshot.png"
im=np.array(Image.open(p).convert("L"))
H,W=im.shape
ox,oy=6,0
nx,ny=382,36
obs=np.zeros((ny,nx),dtype=np.uint8)
for j,y in enumerate(range(oy+3, H-3, 8)):
    for i,x in enumerate(range(ox+3, W-3, 8)):
        obs[j,i]=1 if im[y-2:y+3, x-2:x+3].mean()>127 else 0
print("obs",obs.shape,int(obs.sum()))
# var indexing: predecessor vars 1..ny*nx (same grid size, 0-indexed y*nx+x +1). Out-of-bounds neighbors = constant False (dead), no var.
def var_id(y,x):
    return y*nx+x+1
nvars=ny*nx
from pysat.solvers import Glucose3
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
cnf=CNF()
top=nvars+1
# helper to get neighbor var ids (excluding out-of-bounds -> constant False, omitted from lits? For cardinality sum>=2,sum<=3 with some neighbors constant False, sum over fewer vars (e.g., edge cells have 5 neighbors, corner 3). Good.
# For o==1 cells: need sum>=2, sum<=3 (hard) + forbid s==2 & c==0 (28 clauses, 9 lits each, with out-of-bounds neighbors treated as False (must be dead in pattern? For s==2 patterns with out-of-bounds neighbors (which are dead), those patterns have fewer than 2 live among in-bounds neighbors? Actually s is sum over all 8 neighbors including out-of-bounds (dead, 0). s==2 means exactly 2 live among in-bounds neighbors (since out-of-bounds dead contribute 0). Good – enumerate patterns over in-bounds neighbors only (choose 2 live among k in-bounds, rest dead). Good.
# For o==0 cells: forbid sum==3 (56 patterns over in-bounds? sum==3 means exactly 3 live among in-bounds (since out-of-bounds dead). Enumerate C(k,3) patterns (k=in-bounds count). For edge (k=5): C(5,3)=10 patterns (not 56). Good, fewer clauses at edges. Good! Plus forbid c==1 & sum==2 (C(k,2) patterns, 9 lits? Center + neighbors: center var + k neighbor lits (2 live, k-2 dead) → k+1 lits per clause (6-9 lits). Good.
import math
def neigh_vars(y,x):
    vs=[]
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dx==0 and dy==0:
                continue
            yy,xx=y+dy,x+dx
            if 0<=yy<ny and 0<=xx<nx:
                vs.append(var_id(yy,xx))
            # else out-of-bounds dead -> omit (constant False, contributes 0 to sum, and in forbid patterns must be dead (which holds since constant False dead – no clause needed for out-of-bounds? For forbid patterns where out-of-bounds would need to be live (to reach sum 2/3), such patterns impossible (since out-of-bounds dead), so skip those patterns (don't generate clauses for patterns requiring out-of-bounds live). Good – our enumeration over in-bounds only with exact counts (2 or 3 live among in-bounds) automatically accounts (since out-of-bounds dead contribute 0, sum==2 means exactly 2 live among in-bounds). Good!
    return vs
clauses_added=0
for y in range(ny):
    for x in range(nx):
        o=int(obs[y,x])
        c=var_id(y,x)
        nvs=neigh_vars(y,x)
        k=len(nvs)
        if o==1:
            # sum>=2, sum<=3 via CardEnc (hard). Use sequential counter (efficient for small n=3-8,k=2-3).
            # sum>=2  <=> NOT(sum<=1) . CardEnc.atmost for sum<=1? Actually sum>=2 is atleast 2. Use CardEnc.atleast? pysat has atleast? CardEnc.atleast(lits, bound, top_id, encoding) – yes.
            # sum<=3 via atmost 3 (for k<=8, k=3-8, bound 3; for k<3? Corner with k=3? Corner in-bounds neighbors=3 (corner cell has 3 neighbors). sum>=2,sum<=3 with k=3: sum>=2 (atleast 2 over 3 vars), sum<=3 (trivially true since max 3 <=3, no clauses needed). Good – CardEnc handles (atmost 3 over 3 vars = tautology, no clauses). Good.
            # atleast 2
            if k>=2:
                enc=CardEnc.atleast(lits=nvs, bound=2, top_id=top, encoding=EncType.seqcounter)
                cnf.extend(enc.clauses)
                top=enc.nv+1
            else:
                # k<2 (impossible? min k=3 for corner? Actually corner (0,0) neighbors: (0,1),(1,0),(1,1) =3. Edge non-corner: 5. Interior:8. So k>=3 always. Good – k>=3, so sum>=2 feasible. Good.
                pass
            # atmost 3 (if k>3, need constraint; if k==3, tautology (max 3<=3), skip to save clauses? CardEnc.atmost with bound>=len(lits) returns no clauses (tautology). Still call (returns empty). Good.
            enc2=CardEnc.atmost(lits=nvs, bound=3, top_id=top, encoding=EncType.seqcounter)
            cnf.extend(enc2.clauses)
            top=enc2.nv+1
            # forbid s==2 & c==0: enumerate C(k,2) neighbor patterns (2 live, k-2 dead) + c dead (NOT c). Clause = (c OR NOT(live1) OR NOT(live2) OR dead1 OR dead2 ...) to forbid (NOT c AND live1 AND live2 AND NOT dead...)? Forbid pattern (c==0 AND exactly 2 live among nvs). Exactly 2 live means: choose 2 to be live, rest dead. For each choice (i,j live, rest dead), forbid (NOT c AND vi AND vj AND AND_{m not i,j} NOT vm). Clause = (c OR NOT vi OR NOT vj OR OR_{m} vm). (k+1 lits: c +2 neg + (k-2) pos = k+1 lits, 4-9 lits). Good.
            for i,j in itertools.combinations(range(k),2):
                cl=[c]  # c must be True to avoid forbid? Clause (c OR NOT vi OR NOT vj OR ...). If c==0, vi==1, vj==1, rest dead (vm==0 → vm in clause as pos (vm) which is False (since vm==0), so clause = (False OR False OR False OR False...) = False → forbids. Good.
                cl.append(-nvs[i])
                cl.append(-nvs[j])
                for m in range(k):
                    if m!=i and m!=j:
                        cl.append(nvs[m])
                cnf.append(cl)
                clauses_added+=1
        else:
            # o==0: forbid sum==3 (C(k,3) patterns,  k lits each? Pattern: exactly 3 live among nvs, rest dead. Forbid (live1 AND live2 AND live3 AND NOT dead...). Clause = (NOT live1 OR NOT live2 OR NOT live3 OR dead...). k lits (3 neg + (k-3) pos). Good. Center c unrestricted (any c, since s!=3 required regardless of c). Good.
            if k>=3:
                for combo in itertools.combinations(range(k),3):
                    cl=[]
                    for idx in combo:
                        cl.append(-nvs[idx])
                    for m in range(k):
                        if m not in combo:
                            cl.append(nvs[m])
                    cnf.append(cl)
                    clauses_added+=1
            # forbid c==1 & sum==2: C(k,2) patterns + c live. Forbid (c AND 2 live + rest dead). Clause = (NOT c OR NOT vi OR NOT vj OR rest...). k+1 lits? c neg (1) +2 neg + (k-2) pos = k+1 lits? Actually NOT c (1) + NOT vi (1) + NOT vj (1) + vm (k-2) = k+1 lits? 1+2+(k-2)=k+1. For k=8, 9 lits. Good.
            if k>=2:
                for i,j in itertools.combinations(range(k),2):
                    cl=[-c, -nvs[i], -nvs[j]]
                    for m in range(k):
                        if m!=i and m!=j:
                            cl.append(nvs[m])
                    cnf.append(cl)
                    clauses_added+=1
    if y%12==0 and x==0:
        print(f"row {y} clauses {len(cnf.clauses)} top {top}")
print(f"total clauses {len(cnf.clauses)} vars top {top} (nvars {nvars})")
cnf.to_file("/tmp/life.cnf")
print("wrote /tmp/life.cnf")
