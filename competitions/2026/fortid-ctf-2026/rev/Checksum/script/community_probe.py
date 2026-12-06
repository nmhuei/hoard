exec(open('spine_probe.py').read().split('for root,name')[0])
from networkx.algorithms.community import louvain_communities
from collections import Counter
R=[('AZURE',0x41840,0x52b00),('DB',0x52b10,0x5ae60),('DOG',0x5ae70,0x5c5a0),('FLAG',0x5c5b0,0x6aa00)]
for name,lo,hi in R:
 A=sorted(a for a in syms if lo<=a<=hi)
 n=len(A);base=set(A[:-50])
 H=G.subgraph(base).to_undirected()
 cc=louvain_communities(H,seed=1,resolution=1)
 print(name,'nodes',n,'communities',len(cc),'sizes top',sorted((len(c) for c in cc),reverse=True)[:55])
 for res in [0.2,0.4,0.7,1,1.5,2]:
  cc=louvain_communities(H,seed=1,resolution=res)
  sizes=sorted((len(c) for c in cc),reverse=True)
  print('res',res,'counts',len(cc),'min',min(sizes),'median',sorted(sizes)[len(sizes)//2],'top',sizes[:12])
