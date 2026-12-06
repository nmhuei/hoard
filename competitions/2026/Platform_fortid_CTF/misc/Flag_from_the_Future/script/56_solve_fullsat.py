from pysat.solvers import Glucose3
from pysat.formula import CNF
import numpy as np
import time
print("loading /tmp/life.cnf ...")
cnf=CNF(from_file="/tmp/life.cnf")
print(f"clauses {len(cnf.clauses)} vars {cnf.nv}")
s=Glucose3()
for cl in cnf.clauses:
    s.add_clause(cl)
print("solving ...")
t0=time.time()
sat=s.solve()
print(f"result {sat} time {time.time()-t0:.1f}s")
if sat:
    m=s.get_model()
    # model is list of ints (positive=True, negative=False), length may include auxiliaries (up to nv=40113?). Predecessor vars 1..13752.
    pos=set(x for x in m if x>0)
    ny,nx=36,382
    pre=np.zeros((ny,nx),dtype=np.uint8)
    for y in range(ny):
        for x in range(nx):
            vid=y*nx+x+1
            pre[y,x]=1 if vid in pos else 0
    print("pre live",int(pre.sum()))
    np.save("/tmp/prefull.npy", pre)
    # save image
    from PIL import Image
    # crop to bbox for viewing?
    ys,xs=np.where(pre==1)
    y0,y1=ys.min(),ys.max()+1
    x0,x1=xs.min(),xs.max()+1
    crop=pre[max(0,y0-2):y1+2, max(0,x0-2):x1+2]
    Image.fromarray((crop*255).astype(np.uint8)).resize((crop.shape[1]*3,crop.shape[0]*6),Image.NEAREST).save("/tmp/prefull.png")
    print("saved /tmp/prefull.png",crop.shape)
s.delete()
