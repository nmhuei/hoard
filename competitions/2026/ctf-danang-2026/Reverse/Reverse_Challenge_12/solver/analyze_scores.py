#!/usr/bin/env python3
import itertools, subprocess, urllib.parse, re
import numpy as np
D=np.load('model_arrays.npz')
b2=D['t1']; b1=D['t2']; W1=D['t3']; W2=D['t4']
# FULLY_CONNECTED: out = input @ W.T + b; op0 RELU

def eval_x(x):
    x=np.array(x,dtype=np.float32).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0)
    o=h@W2.T+b2
    oo=o.ravel(); return h.ravel(),oo,(oo[1]-oo[0]).item()

def make(order_pair_vals):
    s=[ord('A')]*16
    pairs=[(3,14),(2,7),(5,8),(9,1),(13,15),(10,0),(11,6),(4,12)]
    for (a,b),(ca,cb) in zip(pairs,order_pair_vals):
        s[a]=ca; s[b]=cb
    return ''.join(chr(c) for c in s)

def raw_bytes(s, mode):
    xs=[ord(c) for c in s]
    if mode=='raw': return xs
    if mode=='div255': return [v/255.0 for v in xs]
    if mode=='div127': return [v/127.0 for v in xs]
    if mode=='printable01': return [(v-32)/94.0 for v in xs]
    if mode=='center255': return [v/127.5-1.0 for v in xs]
    if mode=='minus32': return [v-32 for v in xs]
    if mode=='minus64': return [v-64 for v in xs]
    raise ValueError(mode)

print('weights pair positions per row')
for i,row in enumerate(W1):
    nz=[(j,float(v)) for j,v in enumerate(row) if abs(v)>1e-8]
    print(i,nz,'bias',float(b1[i]),'ratio', nz[0][1]/nz[1][1] if len(nz)==2 else None)
print('W2',W2,'b2',b2,'diff coeff',W2[1]-W2[0], 'bdiff',b2[1]-b2[0])

for mode in ['raw','div255','div127','printable01','center255','minus32','minus64']:
    for cand in ['AAAAAAAAAAAAAAAA','0000000000000000','~~~~~~~~~~~~~~~~','                ','zzzzzzzzzzzzzzzz']:
        h,o,d=eval_x(raw_bytes(cand,mode))
        print(mode,repr(cand), 'out',o,'diff1-0',d,'argmax',int(np.argmax(o)))
    print()

# find min/max diff over pairs independently for each mode and construct extrema
pairs=[(3,14),(2,7),(5,8),(9,1),(13,15),(10,0),(11,6),(4,12)]
chars=list(range(32,127))
for mode in ['raw','div255','div127','printable01','center255','minus32','minus64']:
    best=[None]*8; worst=[None]*8
    base_const=float(b2[1]-b2[0])
    coeff=W2[1]-W2[0]
    for i,(a,b) in enumerate(pairs):
        vals=[]
        for ca in chars:
            for cb in chars:
                x=[0.0]*16
                # other positions zero; contribution row-specific only
                temp=[0]*16; temp[a]=ca; temp[b]=cb
                xx=raw_bytes(''.join(chr(v or 32) for v in temp), mode) # bad for zeros; do direct below
                # direct per mode
                def sc(v):
                    if mode=='raw': return v
                    if mode=='div255': return v/255.0
                    if mode=='div127': return v/127.0
                    if mode=='printable01': return (v-32)/94.0
                    if mode=='center255': return v/127.5-1.0
                    if mode=='minus32': return v-32
                    if mode=='minus64': return v-64
                hi=np.float32(sc(ca)); lo=np.float32(sc(cb))
                # row has weights at a,b; use actual row
                h=max(float(W1[i,a])*float(hi)+float(W1[i,b])*float(lo)+float(b1[i]),0.0)
                contr=float(coeff[i])*h
                vals.append((contr,ca,cb,h))
        best[i]=max(vals)  # max diff contribution
        worst[i]=min(vals)
    maxdiff=base_const+sum(v[0] for v in best)
    mindiff=base_const+sum(v[0] for v in worst)
    print('MODE',mode,'diff range',mindiff,maxdiff)
    print(' maxdiff cand', make([(v[1],v[2]) for v in best]))
    print(' mindiff cand', make([(v[1],v[2]) for v in worst]))
