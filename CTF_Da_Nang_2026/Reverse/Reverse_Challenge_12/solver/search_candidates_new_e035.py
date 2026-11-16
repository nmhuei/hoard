#!/usr/bin/env python3
import numpy as np, requests, urllib3, json, math, time
from scipy.optimize import milp, LinearConstraint, Bounds
urllib3.disable_warnings()
D=np.load('model_arrays.npz'); b2=D['t1']; b1=D['t2']; W1=D['t3']; W2=D['t4']
url='https://06efcb58-6d99-4050-8996-a9f805aee9d7.172.31.102.101.nip.io/api/verify'

# For affine preprocessing x = a*ord + c, ReLU is active if h>0; for most modes below this is true for all printable.
def lin_params(a,c):
    # h = W1@(a*ord+c)+b1; out = W2@h+b2; diff=out1-out0
    const_h = W1.dot(np.ones(16)*c) + b1
    # assume active; caller can verify
    A_h = W1 * a
    const_out = W2.dot(const_h) + b2
    A_out = W2.dot(A_h)
    const_diff = const_out[1]-const_out[0]
    A_diff = A_out[1]-A_out[0]
    return const_out, A_out, const_diff, A_diff

def eval_s(s,a,c):
    x=np.array([a*ord(ch)+c for ch in s],dtype=np.float32).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0); out=(h@W2.T+b2).ravel(); return h.ravel(),out,float(out[1]-out[0])

def solve_abs(A, const, target, lb=32, ub=126, extra_constraints=[]):
    # vars: 16 chars integer + t continuous; minimize t s.t. -t <= A*x+const-target <= t
    cvec=np.r_[np.zeros(16), 1.0]
    integrality=np.r_[np.ones(16), 0]
    bounds=Bounds(np.r_[np.full(16,lb), 0], np.r_[np.full(16,ub), np.inf])
    rows=[]; lo=[]; hi=[]
    row=np.r_[A, -1.0]; rows.append(row); lo.append(-np.inf); hi.append(target-const) # A*x + const - target <= t -> A*x -t <= target-const
    row=np.r_[-A, -1.0]; rows.append(row); lo.append(-np.inf); hi.append(const-target) # -(A*x+const-target)<=t
    for (AA,ll,hh) in extra_constraints:
        rows.append(np.r_[AA,0.0]); lo.append(ll); hi.append(hh)
    constraints=LinearConstraint(np.vstack(rows), np.array(lo), np.array(hi))
    res=milp(c=cvec, integrality=integrality, bounds=bounds, constraints=constraints, options={'time_limit':5, 'mip_rel_gap':0})
    if not res.success:
        return None,res
    xs=np.rint(res.x[:16]).astype(int)
    s=''.join(map(chr,xs)); val=float(A.dot(xs)+const)
    return (s,val,res.fun),res

def solve_linear_obj(A, const, maximize=False, lb=32, ub=126):
    # optimize A*x+const
    cvec=-A if maximize else A
    res=milp(c=cvec, integrality=np.ones(16), bounds=Bounds(np.full(16,lb), np.full(16,ub)), options={'time_limit':5})
    if not res.success: return None,res
    xs=np.rint(res.x).astype(int); s=''.join(map(chr,xs)); val=float(A.dot(xs)+const)
    return (s,val),res

def api(s):
    try:
        r=requests.post(url,json={'password':s},verify=False,timeout=5)
        return r.status_code,r.text.strip()
    except Exception as e:
        return 'ERR',repr(e)

modes={
 'raw':(1,0),
 'div255':(1/255,0),
 'div127':(1/127,0),
 'printable01':(1/94,-32/94),
 'minus32':(1,-32),
 'minus64':(1,-64),
 'center255':(1/127.5,-1),
 'center127':(1/63.5,-1),
}
seen=set()
for name,(a,c) in modes.items():
    const_out,A_out,const_diff,A_diff=lin_params(a,c)
    print('\nMODE',name,'const_out',const_out,'const_diff',const_diff)
    # targets on diff and logits
    jobs=[]
    jobs += [('diff=0',A_diff,const_diff,0.0),('diff=1',A_diff,const_diff,1.0),('diff=-1',A_diff,const_diff,-1.0),('diff=10',A_diff,const_diff,10.0),('diff=-10',A_diff,const_diff,-10.0)]
    jobs += [('out0=0',A_out[0],const_out[0],0.0),('out1=0',A_out[1],const_out[1],0.0),('out0=1',A_out[0],const_out[0],1.0),('out1=1',A_out[1],const_out[1],1.0)]
    for label,A,const,target in jobs:
        sol,res=solve_abs(A,const,target)
        if sol:
            s,val,fun=sol
            h,out,d=eval_s(s,a,c)
            if s not in seen:
                seen.add(s); print(label,repr(s),'val',val,'fun',fun,'out',out,'diff',d,'api',api(s))
    for label,A,const,maxi in [('maxdiff',A_diff,const_diff,True),('mindiff',A_diff,const_diff,False),('maxout1',A_out[1],const_out[1],True),('minout0',A_out[0],const_out[0],False)]:
        sol,res=solve_linear_obj(A,const,maxi)
        if sol:
            s,val=sol
            h,out,d=eval_s(s,a,c)
            if s not in seen:
                seen.add(s); print(label,repr(s),'val',val,'out',out,'diff',d,'api',api(s))
print('\ntested',len(seen),'unique')
