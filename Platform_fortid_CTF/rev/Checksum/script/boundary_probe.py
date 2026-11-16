exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
for name,lo,hi in [('DOG',0x5ae70,0x5c5a0),('DB',0x52b10,0x5ae60),('FLAG',0x5c5b0,0x6aa00),('AZURE',0x41840,0x52b00)]:
 A=sorted(a for a in syms if lo<=a<=hi)[:-50]
 idx={a:i for i,a in enumerate(A)}
 edge=[(idx[a],idx[b]) for a in A for b in calls[a] if b in idx]
 counts=[]
 for k in range(1,len(A)):
  cc=sum((i<k)!=(j<k) for i,j in edge)
  counts.append(cc)
 print('\n'+name,'len',len(A),'edges',len(edge),'crossing min',min(counts),'best 25',sorted((v,i+1) for i,v in enumerate(counts) if 10<i<len(A)-10)[:25])
 for l in range(46,len(A),48):
  near=[(counts[k-1],k) for k in range(max(1,l-10),min(len(A)-1,l+11))]
  print('near',l, 'min',sorted(near)[:3])
  if l>=200:break
