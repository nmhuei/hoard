import numpy as np, qrcode,qrcode.util as util,qrcode.base
from pathlib import Path
from scipy.ndimage import distance_transform_edt
import solve_advanced as s
from warp import samples,med,known,actual
std=np.std(samples.mean(axis=3),axis=2)
S=Path(__file__).resolve().parent
rgb=np.median(samples,axis=2)
chroma=np.ptp(rgb,axis=2)
dist=distance_transform_edt(~(med>150))
W=(med>155)[s.rr,s.cc]
def getobs(ch=7,st=10,v=45,d=3.5):
 D=((med<v)&(chroma<ch)&(std<st)&(dist<d))[s.rr,s.cc]
 return np.where(W,0,1).astype(np.uint8),W|D,D
def make(ecc,payload=b'FortID{'+b'A'*62+b'}'):
 base=np.array(util.create_data(6,ecc,[util.QRData(payload,mode=util.MODE_8BIT_BYTE)]),dtype=np.uint8)
 orig=np.unpackbits(base).astype(np.uint8)
 names=[]
 matrices=[0]*len(orig)
 for c in range(7,69):
  for bit in range(7):
   b=bytearray(payload);b[c]^=1<<bit
   z=np.unpackbits(np.array(util.create_data(6,ecc,[util.QRData(bytes(b),mode=util.MODE_8BIT_BYTE)]),dtype=np.uint8))
   delta=np.nonzero(orig^z)[0]
   v=1<<len(names)
   for p in delta:matrices[p]|=v
   names.append((c,bit))
 return orig,matrices,names
def gauss(rows,rhs,nvar,attempt_solution=False):
 pivots={}
 bad=0; bad_idx=[]
 for idx,(row,sgn) in enumerate(zip(rows,rhs)):
  r=int(row); s=int(sgn)
  while r:
   i=r.bit_length()-1
   if i in pivots:
    q,t=pivots[i];r^=q;s^=t
   else:
    pivots[i]=(r,s);break
  if r==0 and s:
   bad+=1;bad_idx.append(idx)
 if not attempt_solution:return len(pivots),bad,None,bad_idx
 sol=0
 for i in sorted(pivots):
  row,sgn=pivots[i]
  if ((row&sol).bit_count()&1) ^ sgn:sol|=1<<i
 return len(pivots),bad,sol,bad_idx
if __name__=='__main__':
 obs,sel,D=getobs(ch=7,st=10)
 print('obs whites',W.sum(),'darks',D.sum(),'sel',sel.sum(),flush=True)
 for ecc in [1,0,3]:
  try:baseline,A,names=make(ecc)
  except Exception as e:print(e);continue
  print('ecc',ecc,'matrix prepared',len(names),flush=True)
  for mask in range(8):
   m=np.array([util.mask_func(mask)(int(r),int(c)) for r,c in s.coords],dtype=np.uint8)
   expect=baseline^m
   rows=[A[i] for i in np.where(sel)[0]]
   rhs=expect[sel]^obs[sel]
   rank,bad,sol,_=gauss(rows,rhs,len(names),True)
   print('mask',mask,'rank',rank,'contradictions',bad,'free',len(names)-rank,flush=True)
