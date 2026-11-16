import numpy as np, qrcode,qrcode.base,qrcode.util as util,reedsolo
from pathlib import Path
S=Path(__file__).resolve().parent
ns={'__file__':str(S/'decode.py')}
exec(compile((S/'decode.py').read_text().split('for mode in range(4):')[0],str(S/'decode.py'),'exec'),ns)
globals().update({k:ns[k] for k in ['coords','rr','cc','q10','q50','q90','std','whitefrac','neutralfrac','N']})
reedsolo.init_tables(0x11d)
# test validity of RS parity matrix with encoder
for ecc in (1,0,3,2):
 blocks=qrcode.base.rs_blocks(6,ecc)
 n=len(blocks);data=[b.data_count for b in blocks];ecs=[b.total_count-b.data_count for b in blocks]
 sample=qrcode.util.create_data(6,ecc,[qrcode.util.QRData('helloworld2')])
 seq=[]
 for k in range(max(data)):
  for j in range(n):
   if k<data[j]:seq.append((j,k))
 for k in range(max(ecs)):
  for j in range(n):
   if k<ecs[j]:seq.append((j,data[j]+k))
 bufs=[[0]*b.total_count for b in blocks]
 for k,(j,pos) in enumerate(seq):bufs[j][pos]=sample[k]
 for j,b in enumerate(blocks):
  synd=[sum([])] if False else [0]*ecs[j]
  for power in range(ecs[j]):
   s=0
   for i,v in enumerate(bufs[j]):
    s^=reedsolo.gf_mul(v,reedsolo.gf_pow(2,power*(b.total_count-i-1)))
   synd[power]=s
  assert max(synd)==0,(ecc,j,synd)
 print('RS check validated',ecc,len(blocks),[b.total_count for b in blocks],flush=True)

# For each block build all syndrome eqs over GF(2) for the unmasked QR codeword.
# The sampled image bit is masked, so flip by QR mask before constraining it.
def build_equations(ecc,mask,known,values):
 blocks=qrcode.base.rs_blocks(6,ecc)
 n=len(blocks);dc=[b.data_count for b in blocks];ecs=[b.total_count-b.data_count for b in blocks]
 seq=[]
 for k in range(max(dc)):
  for j in range(n):
   if k<dc[j]:seq.append((j,k))
 for k in range(max(ecs)):
  for j in range(n):
   if k<ecs[j]:seq.append((j,dc[j]+k))
 xf=util.mask_func(mask)
 masked=np.array([xf(int(r),int(c)) for r,c in coords],dtype=np.uint8)
 val=(values.astype(np.uint8)^masked)
 obs=known.astype(bool)
 blockind=[[] for _ in blocks]
 for bindex,(j,pos) in enumerate(seq):
  for bitpos in range(8):
   k=8*bindex+bitpos
   blockind[j].append((pos,bitpos,k))
 outcomes=[]
 for j,b in enumerate(blocks):
  data_bits=sorted(blockind[j],key=lambda row:(row[0],row[1]))
  unknown=[entry for entry in data_bits if not obs[entry[2]]]
  idx={entry[2]:i for i,entry in enumerate(unknown)}
  ne=ecs[j]
  rows=[0]*(ne*8);rhs=[0]*(ne*8)
  coeff=[[reedsolo.gf_mul(reedsolo.gf_pow(2, power*(b.total_count-pos-1)), 1 << (7-bitpos))
          for pos in range(b.total_count) for bitpos in range(8)] for power in range(ne)]
  for power in range(ne):
   for pos,bitpos,k in data_bits:
    coef=coeff[power][pos*8+bitpos]
    if obs[k]:
     if val[k]:
      for z in range(8):
       if coef&(1<<z):rhs[power*8+z]^=1
    else:
     maskpos=(1<<idx[k])
     for z in range(8):
      if coef&(1<<z):rows[power*8+z]^=maskpos
  outcomes.append((rows,rhs,unknown,data_bits,obs,val))
 return outcomes,blocks

def solve_linear(rows,rhs,numvar):
 pivots={}
 contradictions=0
 # Sparse binary elimination from msb downward
 for bm,r in zip(rows,rhs):
  while bm:
   pivot=bm.bit_length()-1
   if pivot in pivots:
    bb,rr=pivots[pivot];bm^=bb;r^=rr
   else:
    pivots[pivot]=(bm,r)
    break
  if bm==0 and r:contradictions+=1
 if contradictions: return None, len(pivots),contradictions
 sol=0
 for pivot in sorted(pivots):
  row,r=pivots[pivot]
  if (sol&row).bit_count()%2 != r: sol|=(1<<pivot)
 if len(pivots)<numvar: return None,len(pivots),0
 return sol,len(pivots),0

def decode(ecc,mask,known,values,verbose=False):
 blocks=qrcode.base.rs_blocks(6,ecc)
 out,blocks=build_equations(ecc,mask,known,values)
 successes=[];res=[]
 for (rows,rhs,unknown,data_bits,obs,val),b in zip(out,blocks):
  ans,rank,bad=solve_linear(rows,rhs,len(unknown))
  successes.append((bad,len(unknown),rank,b.total_count-b.data_count))
  if ans is None:res.append(None);continue
  bits=val.copy()
  for i,(pos,bit,k) in enumerate(unknown):bits[k]=(ans>>i)&1
  decoded=np.zeros(b.total_count,dtype=np.uint8)
  for pos,bit,k in data_bits:decoded[pos]|=int(bits[k]) << (7-bit)
  res.append(bytes(decoded))
 return successes,res

if __name__=='__main__':
 from itertools import product
 best=[]
 for stdmax,neut,minwf,w,b in product([12,22,35,60],[.2,.5,.8],[.05,.25,.5],[120,155,185],[50,80,110]):
  bright=(q90>w)&(whitefrac>minwf)
  dark=(q90<b)&(std<stdmax)&(neutralfrac>neut)
  known=(bright|dark)[rr,cc]
  val=dark[rr,cc].astype(np.uint8)
  kcount=int(known.sum())
  if kcount<500:continue
  for ecc in [2]:
   for mask in range(8):
    succ,res=decode(ecc,mask,known,val)
    bm=sum(s[0] for s in succ);rank=sum(s[2] for s in succ)
    if bm<15 or any(z is not None for z in res):
     print('FOUND',stdmax,neut,minwf,w,b,ecc,mask,'known',kcount,'scores',succ,'messages',[r[:30] if r else None for r in res],flush=True)
     if all(z is not None for z in res):exit()
    best.append((bm,-rank,stdmax,neut,minwf,w,b,ecc,mask,kcount,succ))
  if len(best)>4000:best=sorted(best)[:1000]
 print('BEST')
 for z in sorted(best)[:12]:print(z)
