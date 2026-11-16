import numpy as np,heapq,qrcode.base
import bit_solver as m
import recover as rec
from itertools import combinations
from collections import defaultdict
def find_options(target,sigs,penalties,maxweight=5,maxn=50):
 n=len(sigs)
 groups=[{} for _ in range(4)]
 groups[0][0]=[(0.,())]
 for order in [1,2,3]:
  for xs in combinations(range(n),order):
   v=0;wt=0.
   for j in xs:v^=sigs[j];wt+=penalties[j]
   arr=groups[order].setdefault(v,[])
   if len(arr)<3:arr.append((wt,xs));arr.sort()
   elif wt<arr[-1][0]:arr.append((wt,xs));arr.sort();del arr[3:]
 result={}
 for k in range(1,maxweight+1):
  o1=k//2;o2=k-o1
  a=groups[o1];b=groups[o2]
  for val, options in a.items():
   for wt1,xs1 in options:
    for wt2,xs2 in b.get(target^val,[]):
     if set(xs1)&set(xs2):continue
     xs=tuple(sorted(xs1+xs2))
     z=wt1+wt2
     if xs not in result or z<result[xs]:result[xs]=z
  if len(result)>100000:
   result=dict(heapq.nsmallest(5000,result.items(),key=lambda z:z[1]))
 return sorted([(sc,xs) for xs,sc in result.items()])[:maxn]
white=(m.q90>140)&(m.whitefrac>.1)
black=(m.q90<60)&(m.std<15)&(m.neutralfrac>.8)
known=(white|black)[m.rr,m.cc]
val=black[m.rr,m.cc].astype(np.uint8)
for mask in range(8):
 items,blocks=m.build_equations(2,mask,known,val)
 j=0;item=items[j];block=blocks[j]
 target,sigs,ku,rest=rec.get_syndrome_system(item,block)
 pen=[]
 for _,_,gix in ku:
  r,c=m.coords[gix]
  if white[r,c]:cost=6.+2*m.whitefrac[r,c]
  else:cost=1. + float(m.std[r,c])/20
  pen.append(cost)
 opts=find_options(target,sigs,pen,maxweight=5,maxn=250)
 print('MASK',mask,'syndrome_dimension',len(rest),'candidate count',len(opts),'bestCosts',[round(o[0],1) for o in opts[:4]],flush=True)
 for score,op in opts:
  errors=[ku[k][2] for k in op]
  msg,report=rec.fix_and_solve(item,block,errors)
  if msg is None: continue
  data=msg[:block.data_count]
  mode=data[0]>>4
  length=((data[0]&15)<<4)|(data[1]>>4)
  if mode in (1,2,4,7,8) and ((mode!=4) or length<=58):
   print('  CAND',round(score,2),errors,'mode',mode,'length',length,'data',data.hex(),flush=True)
