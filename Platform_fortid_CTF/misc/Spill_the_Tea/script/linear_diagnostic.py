import numpy as np,qrcode.util as util,sys
import bit_solver as m
from pathlib import Path
S=Path(__file__).resolve().parent
def enc(b):
 return np.unpackbits(np.array(util.create_data(6,2,[util.QRData(b,mode=util.MODE_8BIT_BYTE)]),dtype=np.uint8))
if not (S/'basis.npy').exists():
 template=bytearray(b'A'*58)
 base=enc(bytes(template))
 dif=[]
 for j in range(58):
  for bit in range(8):
   b=template.copy();b[j]^=128>>bit
   dif.append(enc(bytes(b))^base)
 A=np.array(dif,dtype=np.uint8).T
 print('basis',A.shape,flush=True)
 np.save(S/'basis.npy',A)
else:A=np.load(S/'basis.npy')
dark=(m.q50[m.rr,m.cc]<120)
q90=m.q90[m.rr,m.cc]
wf=m.whitefrac[m.rr,m.cc]
std=m.std[m.rr,m.cc]
neutral=m.neutralfrac[m.rr,m.cc]
def check(L,mask,whitelevel):
 base=enc(b'FLAG{'+b'A'*(L-6)+b'}')
 sel=(q90>155)&(wf>whitelevel)
 ix=np.where(sel)[0]
 if len(ix)==0:return 0,0,0,0
 maskbits=np.array([util.mask_func(mask)(int(r),int(c)) for r,c in np.array(m.coords)[ix]],dtype=np.uint8)
 tgt=maskbits ^ base[ix]   # observed WHITE raw = 0
 mat=A[np.ix_(ix,np.array([k for j in range(5,L-1) for k in range(j*8,j*8+8)]))]
 # optimize eliminate over GF2, augmented bits using np.packbits (bigint rows)
 n=mat.shape[1];piv={};err=0;score=0
 for row,v in zip(mat,tgt):
  bm=int.from_bytes(np.packbits(np.r_[row,np.zeros((-len(row))%8,dtype=np.uint8)]).tobytes(),'big')
  # leftmost bit corresponds largest bit
  while bm:
   p=bm.bit_length()
   if p in piv:
    bm^=piv[p][0];v^=piv[p][1]
   else:
    piv[p]=(bm,int(v));break
  if bm==0 and v:err+=1
 return len(ix),n,len(piv),err

for L in range(20,59,4):
 print(L,[check(L,k,.25)[-1] for k in range(8)], flush=True)
