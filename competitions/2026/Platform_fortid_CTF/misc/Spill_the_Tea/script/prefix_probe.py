import numpy as np,qrcode.util as u
import bit_solver as m
from pathlib import Path
A=np.load('script/basis.npy')
ix=np.where((m.q90[m.rr,m.cc]>175)&(m.whitefrac[m.rr,m.cc]>.55))[0]
bits=np.array([u.mask_func(mask)(int(m.rr[i]),int(m.cc[i])) for mask in range(8) for i in ix],dtype=np.uint8).reshape(8,-1)
print('SAMPLES',len(ix),flush=True)
def enc(s):
 return np.unpackbits(np.array(u.create_data(6,2,[u.QRData(s,mode=u.MODE_8BIT_BYTE)]),dtype=np.uint8))[ix]
def calc(prefix,L,mask,suffix):
 payload=prefix + b'A'*(L-len(prefix)-len(suffix))+suffix
 base=enc(payload)
 pos=list(range(len(prefix),L-len(suffix)))
 mat=A[np.ix_(ix,[8*j+k for j in pos for k in range(8)])]
 tgt=bits[mask]^base
 piv={}; bad=0
 for row,v in zip(mat,tgt):
  bm=int.from_bytes(np.packbits(np.r_[row,np.zeros((-len(row))%8,dtype=np.uint8)]).tobytes(),'big')
  while bm:
   p=bm.bit_length()
   if p in piv:bm^=piv[p][0];v^=piv[p][1]
   else:piv[p]=(bm,int(v));break
  if bm==0 and v:bad+=1
 return bad,len(ix)-len(piv),len(piv)
prefixes=[(b'FLAG{',b'}'),(b'flag{',b'}'),(b'FortID{',b'}'),(b'fortid{',b'}'),(b'CTF{',b'}'),(b'https://',b''),(b'http://',b''),(b'www.',b'')]
for pf,sf in prefixes:
 best=[]
 for L in range(max(len(pf)+len(sf),12),59):
  for mask in range(8):
   try:bad,excess,rank=calc(pf,L,mask,sf)
   except Exception as e:continue
   if excess>=10:best.append((bad/excess,bad,excess,L,mask))
 z=sorted(best)
 print(pf,sf,z[:8],flush=True)
