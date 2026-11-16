import qrcode.util as u, numpy as np, sys
import bit_solver as m
import color_area as a
A=np.load('script/basis.npy')
OBS=(a.pwhite>.31)|((a.pblack>.24)&(a.pwhite<.17))
BLACK=((a.pblack>.24)&(a.pwhite<.17))&~(a.pwhite>.31)
idx=np.where(OBS[m.rr,m.cc])[0]
raw=BLACK[m.rr,m.cc][idx].astype(np.uint8)
basis=A[idx].astype(np.uint8)
count=len(idx)
def enc(payload):return np.unpackbits(np.array(u.create_data(6,2,[u.QRData(payload,mode=u.MODE_8BIT_BYTE)]),dtype=np.uint8))[idx]
M=np.array([[u.mask_func(mask)(int(m.rr[j]),int(m.cc[j])) for j in idx] for mask in range(8)],dtype=np.uint8)
# pack 7 bit ascii variables (bit7 stays 0)
base_rows=[]
for row in basis:
 v=0
 for j in range(58):
  for k in range(1,8):
   if row[j*8+k]:v|=1<<(7*j+(k-1))
 base_rows.append(v)
print('known bits',count,'white',count-int(raw.sum()),'black',int(raw.sum()),flush=True)
def syndrome(L):
 limit=(1<<(7*L))-1
 piv={}
 checks=[]
 for i,v in enumerate(base_rows):
  bm=v&limit;origin=1<<i
  while bm:
   p=bm.bit_length()-1
   if p in piv:bm^=piv[p][0];origin^=piv[p][1]
   else:piv[p]=(bm,origin);break
  if bm==0:checks.append(origin)
 signs=[0]*count
 for j,bit in enumerate(checks):
  while bit:
   lsb=bit&-bit
   k=lsb.bit_length()-1
   signs[k]|=1<<j
   bit^=lsb
 return signs,len(piv),checks
results=[]
for L in range(4,59):
 signs,rank,checks=syndrome(L)
 base=enc(b'A'*L)
 for mask in range(8):
  rhs=raw^base^M[mask]
  target=0
  for i in np.where(rhs)[0]:target^=signs[i]
  if not target:
   print('FOUND EXACT',L,mask,'rank',rank,'checks',len(checks),flush=True)
   results.append((L,mask,[],rank))
   continue
  d={}
  for i,s in enumerate(signs):
   if s not in d:d[s]=i
  if target in d:
   opts=[d[target]]
   print('FOUND ONE',L,mask,opts,'rank',rank,'checks',len(checks),flush=True)
   results.append((L,mask,opts,rank))
   continue
  pairs=[]
  for i,s in enumerate(signs):
   if (target^s) in d and d[target^s]>i:pairs.append((i,d[target^s]))
  if pairs:
   print('FOUND TWO',L,mask,len(pairs),pairs[:5],'rank',rank,'checks',len(checks),flush=True)
   results.append((L,mask,list(pairs[0]),rank))
   continue
print('TOTAL',len(results),flush=True)
for L,mask,errors,rank in results:
 if rank<7*L or errors and len(errors)>2:continue
 bas=enc(b'A'*L)
 rhs=(raw^bas^M[mask]).copy()
 for e in errors:rhs[e]^=1
 piv={}
 for i,v in enumerate(base_rows):
  bm=v&((1<<(7*L))-1);value=int(rhs[i])
  while bm:
   p=bm.bit_length()-1
   if p in piv:bm^=piv[p][0];value^=piv[p][1]
   else:piv[p]=(bm,value);break
 if len(piv)<7*L:continue
 sol=0
 for p in sorted(piv):
  bm,value=piv[p]
  if (sol&bm).bit_count()%2 !=value:sol|=1<<p
 bb=bytearray(b'A'*L)
 for j in range(L):
  for k in range(1,8):
   if (sol>>(7*j+k-1))&1:bb[j]^=(128>>k)
 print('CANDIDATE',L,mask,errors,repr(bytes(bb)),flush=True)
