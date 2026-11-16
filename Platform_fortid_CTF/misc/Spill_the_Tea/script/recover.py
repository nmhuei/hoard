import bit_solver as m
import numpy as np,reedsolo,qrcode.base
from itertools import combinations
from collections import defaultdict
def get_syndrome_system(item,block):
 rows,rhs,unknown,data_bits,obs,val=item
 ku=[e for e in data_bits if obs[e[2]]]
 kn={e[2]:i for i,e in enumerate(ku)}
 ne=block.total_count-block.data_count
 kmasks=[0]*(ne*8)
 for pw in range(ne):
  for pos,bit,k in ku:
   coeff=reedsolo.gf_mul(reedsolo.gf_pow(2,pw*(block.total_count-pos-1)),1<<(7-bit))
   for z in range(8):
    if coeff&(1<<z):kmasks[pw*8+z]^=1<<kn[k]
 pivots={}
 rest=[]
 for bm,km,v in zip(rows,kmasks,rhs):
  while bm:
   pivot=bm.bit_length()-1
   if pivot in pivots:
    bb,kk,rr=pivots[pivot];bm^=bb;km^=kk;v^=rr
   else:
    pivots[pivot]=(bm,km,v)
    break
  if not bm:rest.append((km,v))
 target=sum(v<<j for j,(kk,v) in enumerate(rest))
 signatures=[]
 for i in range(len(ku)):
  signatures.append(sum((((kk>>i)&1)<<j) for j,(kk,v) in enumerate(rest)))
 return target,signatures,ku,rest

def corrections(target,sigs,max_candidates=4):
 if target==0:return [()]
 keys={}
 for i,s in enumerate(sigs):
  keys.setdefault(s,[]).append(i)
 out=[]
 if target in keys:
  out.extend([(k,) for k in keys[target]])
  return out
 # target as XOR two column signatures
 for i,s in enumerate(sigs):
  x=target^s
  if x in keys:
   for k in keys[x]:
    if k>i:out.append((i,k))
 if out:return out[:max_candidates]
 # XOR three signatures (can find by pair map)
 pair=defaultdict(list)
 for i in range(len(sigs)):
  for j in range(i+1,len(sigs)):pair[sigs[i]^sigs[j]].append((i,j))
 for k,s in enumerate(sigs):
  for i,j in pair.get(target^s,[]):
   if j<k:out.append((i,j,k))
   if len(out)> max_candidates*20:return out[:max_candidates]
 if out:return out[:max_candidates]
 return []
def fix_and_solve(item,block,errors):
 rows,rhs,unknown,data_bits,obs,val=item
 bit=val.copy()
 for k in errors:bit[k]^=1
 # RHS must toggle by full contribution (each error position known)
 ne=block.total_count-block.data_count
 n_rhs=rhs.copy()
 for pos,b,k in data_bits:
  if k not in errors:continue
  for pw in range(ne):
   coeff=reedsolo.gf_mul(reedsolo.gf_pow(2,pw*(block.total_count-pos-1)),1<<(7-b))
   for z in range(8):
    if coeff&(1<<z):n_rhs[pw*8+z]^=1
 answer,rank,bad=m.solve_linear(rows,n_rhs,len(unknown))
 if answer is None:return None,(rank,bad,len(unknown))
 for i,entry in enumerate(unknown):bit[entry[2]]=(answer>>i)&1
 words=np.zeros(block.total_count,dtype=np.uint8)
 for pos,b,k in data_bits:words[pos]|=int(bit[k])<<(7-b)
 verify=reedsolo.rs_check(bytes(words),ne)
 return bytes(words),(rank,bad,verify)

def run(ecc=2,mask=0,w=140,b=60,stdmax=15,neut=.8,whitef=.1):
 bright=(m.q90>w)&(m.whitefrac>whitef)
 dark=(m.q90<b)&(m.std<stdmax)&(m.neutralfrac>neut)
 known=(bright|dark)[m.rr,m.cc]
 val=dark[m.rr,m.cc].astype(np.uint8)
 items,blocks=m.build_equations(ecc,mask,known,val)
 results=[]
 for j,(item,block) in enumerate(zip(items,blocks)):
  target,sigs,ku,rest=get_syndrome_system(item,block)
  options=corrections(target,sigs)
  print('  block',j,'remaining_checks',len(rest),'syndrome',str(hex(target)),'knownbits',len(ku),'unknownbits',len(item[2]),'potential_flips',len(options),'errors',[[ku[v][2] for v in op] for op in options[:4]],flush=True)
  decoded=[]
  for op in options:
   errors=[ku[v][2] for v in op]
   data,report=fix_and_solve(item,block,errors)
   if data is not None:
    decoded.append((errors,data))
    print('       recovered',errors,'data=',data[:block.data_count], report,flush=True)
  results.append(decoded)
 return results
if __name__=='__main__':
 for mask in range(8):
  print('\nMASK',mask,flush=True);run(mask=mask)
