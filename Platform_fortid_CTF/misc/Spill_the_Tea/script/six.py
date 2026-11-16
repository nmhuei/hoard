import mitm as a, recover as r,bit_solver as m
import time
t0=time.time()
out,b=m.build_equations(2,0,a.known,a.val)
target,sigs,ku,rest=r.get_syndrome_system(out[2],b[2])
n=len(sigs)
print('vars',n,'checks',len(rest),flush=True)
triple={}
for i in range(n):
 for j in range(i+1,n):
  x=sigs[i]^sigs[j]
  for k in range(j+1,n):
   key=x^sigs[k]
   if key not in triple:triple[key]=(i,j,k)
print('triples',len(triple),'seconds',time.time()-t0,flush=True)
for mask in range(8):
 out,b=m.build_equations(2,mask,a.known,a.val)
 target,ss,ku,rest=r.get_syndrome_system(out[2],b[2])
 results=[]
 for key,indices in triple.items():
  other=triple.get(target^key)
  if other is not None and indices[-1]<other[0]:
   combined=indices+other
   errors=[ku[i][2] for i in combined]
   data,rep=r.fix_and_solve(out[2],b[2],errors)
   if data is not None:results.append((errors,data[:15]))
   if len(results)>10:break
 print('mask',mask,'6error solutions',len(results),'data',results[:3],'seconds',round(time.time()-t0,1),flush=True)
