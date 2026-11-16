#!/usr/bin/env python3
"""Extract weighted internal-child splits and approximately 50-function 'character units'."""
exec(open('spine_probe.py').read().split('for root,name')[0])
from functools import lru_cache
@lru_cache(None)
def size(u):return 1+sum(size(c) for c in calls[u] if calls[c])
roots={'AZURE':0x52b00,'DB':0x5ae60,'DOG':0x5c5a0,'FLAG':0x6aa00}
for name,root in roots.items():
    spine=[root]
    while True:
        node=spine[-1];children=[c for c in calls[node] if calls[c]]
        if len(children)!=1 or len(spine)>50:break
        spine.append(children[0])
    # nearest to non-unary root in code graph; the spine extends through first branch
    branching=spine[-1]
    children=[(c,size(c),checksum(c)) for c in calls[branching] if calls[c]]
    print(name,'total internal',size(root),'leading strictly-unary nodes',len(spine)-1,
          'first branching',hex(branching),size(branching),'branches',
          [(hex(c),s,hex(e),round(s/50,1)) for c,s,e in children])
    print('outer prefixes checksum',[(hex(node),hex(checksum(node))) for node in spine[:3]])
