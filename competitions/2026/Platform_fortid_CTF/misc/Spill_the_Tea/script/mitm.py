import recover as r,bit_solver as m
from collections import defaultdict
import time
white=(m.q90>140)&(m.whitefrac>.1)
dark=(m.q90<60)&(m.std<15)&(m.neutralfrac>.8)
known=(white|dark)[m.rr,m.cc]
val=dark[m.rr,m.cc].astype('uint8')
def find_corrections(target,sigs):
 n=len(sigs)
 singles={}
 for i,s in enumerate(sigs):singles.setdefault(s,[]).append(i)
 pairs=defaultdict(list)
 for i in range(n):
  for j in range(i+1,n):pairs[sigs[i]^sigs[j]].append((i,j))
 if target==0:return [()]
 if target in singles:return [(i,) for i in singles[target]]
 for i,s in enumerate(sigs):
  for j in singles.get(target^s,[]):
   if i<j:return [(i,j)]
 for k,s in enumerate(sigs):
  for i,j in pairs.get(target^s,[]):
   if j<k:return [(i,j,k)]
 for x,aa in pairs.items():
  for i,j in pairs.get(target^x,[]):
   for a,b in aa:
    if b<i:return [(a,b,i,j)]
 for i in range(n):
  for j in range(i+1,n):
   for k in range(j+1,n):
    for a,b in pairs.get(target^sigs[i]^sigs[j]^sigs[k],[]):
     if b<i:return [(a,b,i,j,k)]
 return []
if __name__=='__main__':
 for mask in range(8):
  st=time.time()
  out,blocks=m.build_equations(2,mask,known,val)
  t,s,ku,rest=r.get_syndrome_system(out[2],blocks[2])
  corrections=find_corrections(t,s)
  print('mask',mask,'constraints',len(rest),'errors',corrections,'seconds',round(time.time()-st,1),flush=True)
  for cand in corrections:
   errs=[ku[i][2] for i in cand]
   data,report=r.fix_and_solve(out[2],blocks[2],errs)
   print('recovered',data[:15] if data else None,repr(errs),report,flush=True)
