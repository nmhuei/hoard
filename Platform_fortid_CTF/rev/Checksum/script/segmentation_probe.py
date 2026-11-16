exec(open('spine_probe.py').read().split('for root,name')[0])
from functools import reduce
from operator import xor
A=sorted(x for x in syms if 0x5ae70<=x<=0x5c5a0)
ix={x:i for i,x in enumerate(A)}

def features(l,r):
 group=A[l:r]; members=set(group)
 inedge=set(c for a in group for c in calls[a] if c in members)
 heads=[a for a in group if a not in inedge]
 tails=[a for a in group if not any(c in members for c in calls[a])]
 ext=[c for a in group for c in calls[a] if c not in members]
 sides=[c for c in ext if c not in ix]
 d={'all-local': [local[a] for a in group], 'all-effect':[checksum(a) for a in group],
    'heads-local':[local[a] for a in heads], 'heads-effect':[checksum(a) for a in heads],
    'tails-local':[local[a] for a in tails], 'tails-effect':[checksum(a) for a in tails],
    'external-local':[local[a] for a in ext], 'external-effect':[checksum(a) for a in ext],
    'outside-local':[local[a] for a in sides], 'outside-effect':[checksum(a) for a in sides],
    'last-local':[local[group[-1]]], 'last-effect':[checksum(group[-1])],
    'first-local':[local[group[0]]], 'first-effect':[checksum(group[0])] }
 result={}
 for label,v in d.items():
  result[label+'-xor']=reduce(xor,v,0)
  result[label+'-sum']=sum(v)&255
 return result

length=147
features0={}
for l in range(0,length):
 for r in range(l+1,min(length,l+85)+1):
  if r-l>=22:features0[l,r]=features(l,r)
print('total intervals',len(features0))
metrics=list(next(iter(features0.values())))
for metric in metrics:
 matches=[]
 for i in range(25,76):
  if features0[0,i][metric]!=ord('d'):continue
  for j in range(i+25,min(i+77,length-25)):
   if features0[i,j][metric]==ord('o') and features0[j,length][metric]==ord('g'):
    matches.append((i,j,length))
 if matches:print('MATCH',metric,matches[:50],'COUNT',len(matches))
print('closest near known chars for different boundaries:')
for metric in ['heads-effect-xor','all-local-xor','external-effect-xor','outside-local-xor']:
 for lo,hi in [(0,50),(50,100),(100,147)]:
  print(metric,(lo,hi),hex(features0[lo,hi][metric]))
