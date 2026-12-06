import numpy as np, qrcode,qrcode.util as u
from qrcode.constants import ERROR_CORRECT_H
import bit_solver as m
N=41;total=172
# the first 60 interleaved bytes are systematic, remaining 112 are ECC
white=(m.q90[m.rr,m.cc]>150)&(m.whitefrac[m.rr,m.cc]>.10)
black=(m.q90[m.rr,m.cc]<60)&(m.std[m.rr,m.cc]<10)&(m.neutralfrac[m.rr,m.cc]>.9)
reliable=(white|black).astype(np.uint8)
observed=black.astype(np.uint8)
print('reliable bits',int(reliable.sum()),'W',int(white.sum()),'B',int(black.sum()),flush=True)
matches=[]
for L in range(6,59):
 words=[]
 for ch in 'abXZ!7_?':
  s='FLAG{' + ch*(L-6) + '}'
  try:
   b=np.array(u.create_data(6,2,[u.QRData(s,mode=u.MODE_8BIT_BYTE)]),dtype=np.uint8)
  except Exception:continue
  words.append(np.unpackbits(b))
 if not words:continue
 eq=np.all(np.array(words)==words[0],axis=0)
 eq[60*8:]=False
 if int(eq.sum())<5:continue
 for mask in range(8):
  fn=u.mask_func(mask);msk=np.array([fn(int(r),int(c)) for r,c in m.coords],dtype=np.uint8)
  observed_u=observed^msk
  q=eq&reliable.astype(bool)
  bad=(observed_u!=words[0])&q
  ws=int(np.sum(q));err=int(np.sum(bad));score=0.
  for i in np.where(q)[0]:
   score+=1 if not bad[i] else -3
  matches.append((err,ws,L,mask,round(score,1),int(eq.sum())))
for v in sorted(matches,key=lambda z:(z[0]/max(1,z[1]),-z[1]))[:40]:print(v)
print('LEN RANK:')
for mask in range(8):
 z=sorted((q for q in matches if q[3]==mask),key=lambda z: (z[0]/max(1,z[1]),-z[1]))[:4]
 print(mask,z)
