import numpy as np
import z3
crop=np.load("/tmp/crop.npy")
H,W=crop.shape
# predecessor with 1 border: (H+2)x(W+2)
PH,PW=H+2,W+2
P=[[z3.Bool(f"p_{y}_{x}") for x in range(PW)] for y in range(PH)]
s=z3.Solver()
# border dead
for y in range(PH):
    for x in range(PW):
        if y==0 or y==PH-1 or x==0 or x==PW-1:
            s.add(z3.Not(P[y][x]))
# life constraints: observed[y,x] corresponds to predecessor center (y+1,x+1)
for y in range(H):
    for x in range(W):
        cy,cx=y+1,x+1
        c=P[cy][cx]
        neigh=[P[cy+dy][cx+dx] for dy in (-1,0,1) for dx in (-1,0,1) if not (dx==0 and dy==0)]
        # sum as int
        sm=z3.Sum([z3.If(v,1,0) for v in neigh])
        o=int(crop[y,x])
        if o==1:
            # (sm==3) or (c and sm==2)
            s.add(z3.Or(sm==3, z3.And(c, sm==2)))
        else:
            # not birth and not survival
            s.add(sm!=3)
            s.add(z3.Or(z3.Not(c), sm!=2))
print("checking...")
r=s.check()
print(r)
if r==z3.sat:
    m=s.model()
    pre=np.zeros((PH,PW),dtype=np.uint8)
    for y in range(PH):
        for x in range(PW):
            v=m.eval(P[y][x], model_completion=True)
            pre[y,x]=1 if z3.is_true(v) else 0
    print("pre live",int(pre.sum()))
    for row in pre:
        print(''.join('#' if v else '.' for v in row))
    np.save("/tmp/pre20.npy", pre)
else:
    print("unsat/unknown")
