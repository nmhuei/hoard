exec(open('spine_probe.py').read().split('for root,name')[0])
from functools import cache
from collections import Counter
@cache
def count(u): return 1+sum(count(v) for v in calls[u] if calls[v])
roots={'AZURE':0x52b00,'DB':0x5ae60,'DOG':0x5c5a0,'FLAG':0x6aa00}
for name,r in roots.items():
 path=[r]
 while len(path)<52:
  cur=path[-1];cc=[c for c in calls[cur] if calls[c]]
  if not cc: break
  path.append(max(cc,key=count))
 vals=[local[a] for a in path[:50]];diff=[checksum(path[i])^checksum(path[i+1]) for i in range(min(50,len(path)-1))];ca=[checksum(a) for a in path[:50]]
 print(name,'depth',len(path),'locals',bytes(vals).hex(),'effects',bytes(ca).hex(),'diff',bytes(diff).hex())
 print('calls by wrapper',Counter(len(calls[a]) for a in path[:50]))
