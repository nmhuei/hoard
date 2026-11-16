import numpy as np, json, requests, urllib3
from scipy.optimize import milp, Bounds
urllib3.disable_warnings()
z=np.load('model_arrays.npz'); b2=z['t1']; b1=z['t2']; W1=z['t3']; W2=z['t4']
base='https://afcb24c8-3df9-4376-a326-253ca2a01745.172.31.102.101.nip.io/api/verify'

def api(s):
    r=requests.post(base,json={'password':s},verify=False,timeout=4)
    return r.status_code,r.text.strip()

def transform_expr(mode):
    if mode=='raw': return 1.0,0.0
    if mode=='div255': return 1/255,0.0
    if mode=='div127': return 1/127,0.0
    if mode=='printable01': return 1/94,-32/94
    if mode=='center127': return 1/127.5,-1.0
    if mode=='minus32': return 1.0,-32.0
    if mode=='minus64': return 1.0,-64.0
    if mode=='minus79': return 1.0,-79.0
    raise ValueError(mode)

def eval_s(s,mode):
    m,c=transform_expr(mode)
    x=np.array([ord(ch)*m+c for ch in s],dtype=np.float32).reshape(1,16)
    h=np.maximum(0,x@W1.T+b1); o=(h@W2.T+b2).ravel()
    return o, float(o[1]-o[0])

def optimize(mode, fixed, objective='diffmax'):
    m,c0=transform_expr(mode)
    n=16
    lin = (W2[1]-W2[0]) @ W1
    coeff = lin*m
    if objective=='diffmax': c=-coeff
    elif objective=='diffmin': c=coeff
    elif objective=='out0min': c=(W2[0]@W1)*m
    elif objective=='out1max': c=-(W2[1]@W1)*m
    else: raise ValueError(objective)
    lb=np.full(n,32.0); ub=np.full(n,126.0)
    for i,ch in fixed.items(): lb[i]=ub[i]=ord(ch)
    res=milp(c=c, integrality=np.ones(n), bounds=Bounds(lb,ub), options={'time_limit':3,'mip_rel_gap':0})
    if not res.success:
        return None
    vals=np.rint(res.x).astype(int)
    s=''.join(chr(v) for v in vals)
    return s, eval_s(s,mode)

patterns=[]
patterns.append(('FLAG10',{0:'F',1:'L',2:'A',3:'G',4:'{',15:'}'}))
patterns.append(('flag10',{0:'f',1:'l',2:'a',3:'g',4:'{',15:'}'}))
patterns.append(('FLAGprefix',{0:'F',1:'L',2:'A',3:'G',4:'{'}))

seen=set()
for pname,fixed in patterns:
  print('PAT',pname)
  for mode in ['raw','div255','div127','printable01','center127','minus32','minus64','minus79']:
    for obj in ['diffmax','diffmin','out0min','out1max']:
      got=optimize(mode,fixed,obj)
      if not got: continue
      s,(o,d)=got
      if s in seen: continue
      seen.add(s)
      status,resp=api(s)
      print(mode,obj,repr(s),'out',o,'diff',d,'api',status,resp)
      if 'true' in resp.lower(): raise SystemExit
print('tested',len(seen))
