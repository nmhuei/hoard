#!/usr/bin/env python3
import numpy as np
from pathlib import Path
z=np.load(Path(__file__).resolve().parents[1]/'model_arrays_d19f_0ad372.npz')
W1=next(z[k] for k in z.files if z[k].shape==(8,16))
b1=next(z[k] for k in z.files if z[k].shape==(8,))
W2=next(z[k] for k in z.files if z[k].shape==(2,8))
b2=next(z[k] for k in z.files if z[k].shape==(2,))
false_probes={
 'A16':'A'*16,
 'space16':' '*16,
 'tilde16':'~'*16,
 'zero16':'0'*16,
 'candidate1':'RJaxxxxx9xAOOxx+',
 'candidate2':'CG<00000O0LEE00W',
 'candidate3':'ealxxxxxYx\\ccxxQ',
 'suffix_flag':'FLAG{3ba30d527d}',
 'suffix_lower':'flag{3ba30d527d}',
}
# Candidate preprocessors. x = f(ord(byte)).
modes={
 'raw':lambda a:a.astype(float),
 'div255':lambda a:a.astype(float)/255.0,
 'div127':lambda a:a.astype(float)/127.0,
 'printable01':lambda a:(a.astype(float)-32.0)/94.0,
 'center255':lambda a:a.astype(float)/127.5-1.0,
 'neg_center255':lambda a:1.0-a.astype(float)/127.5,
 'minus95':lambda a:a.astype(float)-95.0,
 'neg_minus95':lambda a:95.0-a.astype(float),
 'minus64':lambda a:a.astype(float)-64.0,
 'neg_minus64':lambda a:64.0-a.astype(float),
}
conds={
 'argmax1':lambda o:o[1]>o[0],
 'argmax0':lambda o:o[0]>o[1],
 'out1_pos':lambda o:o[1]>0,
 'out0_pos':lambda o:o[0]>0,
 'out1_gt_1':lambda o:o[1]>1,
 'out0_lt_0':lambda o:o[0]<0,
 'diff_gt_10':lambda o:o[1]-o[0]>10,
 'diff_lt_-10':lambda o:o[1]-o[0]<-10,
}
def run(s, mode):
    arr=np.frombuffer(s.encode('latin1'),dtype=np.uint8).astype(float)
    x=mode(arr).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0.0)
    o=(h@W2.T+b2).ravel()
    return h.ravel(),o
print('# Hypothesis filter: known server-false probes that each hypothesis would incorrectly accept')
print('mode,condition,false_accept_count,false_accept_names')
for mname,mode in modes.items():
    for cname,cond in conds.items():
        bad=[]
        for pname,s in false_probes.items():
            if len(s)!=16: continue
            h,o=run(s,mode)
            if cond(o): bad.append(pname)
        print(f'{mname},{cname},{len(bad)},'+'|'.join(bad))
print('\n# local outputs for probes')
for pname,s in false_probes.items():
    if len(s)!=16: continue
    print('\nprobe',pname,repr(s))
    for mname,mode in modes.items():
        h,o=run(s,mode)
        print(f' {mname:13s} out0={o[0]:10.4f} out1={o[1]:10.4f} diff={o[1]-o[0]:10.4f} active={(h>0).sum()}')
