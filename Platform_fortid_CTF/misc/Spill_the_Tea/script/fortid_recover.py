import numpy as np,qrcode.util as u
import bit_solver as m
import color_area as a
A=np.load('script/basis.npy')
def enc(b):return np.unpackbits(np.array(u.create_data(6,2,[u.QRData(b,mode=u.MODE_8BIT_BYTE)]),dtype=np.uint8))
for whiteness in [.25,.30,.35,.40,.45,.50]:
 white=(a.pwhite>whiteness)
 ix=np.where(white[m.rr,m.cc])[0]
 M=np.array([[u.mask_func(mask)(int(m.rr[j]),int(m.cc[j])) for j in ix] for mask in range(8)],dtype=np.uint8)
 # columns 7-bit ASCII for chars at byte positions 7..56 (others constant)
 rows=[]
 for k in ix:
  v=0
  for j in range(7,57):
   for i in range(1,8):
    if A[k,8*j+i]:v|=1<<(7*(j-7)+(i-1))
  rows.append(v)
 print('WHITE_T',whiteness,'count',len(ix),flush=True)
 for L in range(20,59):
  nvar=(L-8)*7
  if len(ix)<nvar+8:continue
  lim=(1<<nvar)-1
  piv={};zeros=[]
  for i,whole in enumerate(rows):
   bm=whole&lim;origin=1<<i
   while bm:
    p=bm.bit_length()-1
    if p in piv:bm^=piv[p][0];origin^=piv[p][1]
    else:piv[p]=(bm,origin);break
   if bm==0:zeros.append(origin)
  sig=[0]*len(ix)
  for j,mask in enumerate(zeros):
   while mask:
    bit=mask&-mask;k=bit.bit_length()-1
    sig[k]|=1<<j;mask^=bit
  b=enc(b'FortID{'+b'A'*(L-8)+b'}')[ix]
  sset={s:i for i,s in enumerate(sig)}
  for mask in range(8):
   target=0
   rhs=b ^ M[mask]
   for i in np.where(rhs)[0]:target^=sig[i]
   if target==0:
    print('ZERO',L,mask,'rank',len(piv),'syndrome_dims',len(zeros),flush=True)
    continue
   if target in sset:
    print('ONE',L,mask,'e',sset[target],'rank',len(piv),'dims',len(zeros),flush=True)
    continue
   found=[]
   for i,s in enumerate(sig):
    j=sset.get(target^s,-1)
    if j>i:found.append((i,j))
   if found:
    print('TWO',L,mask,'errors',found[:3],'rank',len(piv),'dims',len(zeros),flush=True)
