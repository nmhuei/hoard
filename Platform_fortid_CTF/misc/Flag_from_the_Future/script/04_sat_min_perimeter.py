import numpy as np
import z3
crop=np.load("/tmp/crop.npy")
H,W=crop.shape
PH,PW=H+2,W+2
P=[[z3.Bool(f"p_{y}_{x}") for x in range(PW)] for y in range(PH)]
opt=z3.Optimize()
# border dead? For interior crop (x 10..30, not image edge), border NOT dead. Leave free except top/bottom (full height, top/bottom are image edges? y 8..28, top 8 (not edge 0), bottom 28 (not edge 35). So all borders interior, leave free. No border constraints.
# life constraints
for y in range(H):
    for x in range(W):
        cy,cx=y+1,x+1
        c=P[cy][cx]
        neigh=[P[cy+dy][cx+dx] for dy in (-1,0,1) for dx in (-1,0,1) if not (dx==0 and dy==0)]
        sm=z3.Sum([z3.If(v,1,0) for v in neigh])
        o=int(crop[y,x])
        if o==1:
            opt.add(z3.Or(sm==3, z3.And(c, sm==2)))
        else:
            opt.add(sm!=3)
            opt.add(z3.Or(z3.Not(c), sm!=2))
# perimeter: sum over horizontal + vertical edges between live/dead (including border? Assume outside 0? For interior crop, outside unknown, ignore border edges, only internal edges)
perim_terms=[]
for y in range(PH):
    for x in range(PW-1):
        a=P[y][x]
        b=P[y][x+1]
        # edge contributes 1 if a != b
        perim_terms.append(z3.If(a!=b,1,0))
for y in range(PH-1):
    for x in range(PW):
        a=P[y][x]
        b=P[y+1][x]
        perim_terms.append(z3.If(a!=b,1,0))
perim=z3.Sum(perim_terms)
h=opt.minimize(perim)
print("optimizing...")
r=opt.check()
print(r)
if r==z3.sat:
    m=opt.model()
    pre=np.zeros((PH,PW),dtype=np.uint8)
    for y in range(PH):
        for x in range(PW):
            v=m.eval(P[y][x], model_completion=True)
            pre[y,x]=1 if z3.is_true(v) else 0
    print("pre live",int(pre.sum()),"perim",m.eval(perim))
    for row in pre:
        print(''.join('#' if v else '.' for v in row))
    np.save("/tmp/pre20_minperim.npy", pre)
