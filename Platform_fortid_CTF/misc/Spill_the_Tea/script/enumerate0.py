import color_area as a, bit_solver as b, numpy as np
known=(a.white|a.black)[b.rr,b.cc]
base=a.black[b.rr,b.cc].astype(np.uint8)
def bases(rows,rhs,n):
 piv={}
 for row,r in zip(rows,rhs):
  r=int(r)
  while row:
   p=row.bit_length()-1
   if p in piv:
    x,y=piv[p];row^=x;r^=y
   else:piv[p]=(row,r);break
  if not row and r:return None,None,None
 free=[i for i in range(n) if i not in piv]
 def solve(x):
  for k in sorted(piv):
   row,bit=piv[k]
   if ((row & x).bit_count()&1)^bit:x^=1<<k
  return x
 return solve(0),[solve(1<<i)^solve(0) for i in free],len(piv)
for flips in [[],[2],[2,7]]:
 vals=base.copy()
 for k in flips:vals[k]^=1
 out,blocks=b.build_equations(2,1,known,vals)
 rows,rhs,unknown,data_bits,obs,val=out[0]
 start,vectors,rank=bases(rows,rhs,len(unknown))
 if start is None:print('contradiction',flips);continue
 print('flips',flips,'nullity',len(vectors),'rank',rank,flush=True)
 if len(vectors)>18:continue
 scores=[]
 for mask in range(1<<len(vectors)):
  x=start
  for i,basis in enumerate(vectors):
   if (mask>>i)&1:x^=basis
  bits=val.copy()
  for i,(_,_,k) in enumerate(unknown):bits[k]=(x>>i)&1
  word=np.zeros(blocks[0].total_count,dtype=np.uint8)
  for pos,bit,k in data_bits:word[pos]|=int(bits[k])<<(7-bit)
  msg=bytes(word[:blocks[0].data_count]);st=''.join(f'{z:08b}' for z in msg)
  mode=int(st[:4],2);length=int(st[4:12],2)
  chars=[int(st[12+j:20+j],2) for j in range(0,len(st)-19,8)]
  score=sum(32<=c<=126 for c in chars)
  scores.append((score,mode,length,bytes(chars),msg.hex()))
 print('TOP',*[x for x in sorted(scores,reverse=True)[:8]],sep='\n')
