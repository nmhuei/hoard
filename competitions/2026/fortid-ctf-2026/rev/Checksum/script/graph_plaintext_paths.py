"""Search for exact known ASCII words encoded along directed call edges in static graph.
Includes direct node bytes, computed node effects and simple XOR-difference labels.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
from functools import lru_cache
from collections import Counter
cases=[
 ('DOG',0x5ae70,0x5c5a0,b'dog'),
 ('FLAG',0x5c5b0,0x6aa00,b'FortID{'),
]
methods={
 'local node':lambda a,b:local[a],
 'effect node':lambda a,b:checksum(a),
 'local child':lambda a,b:local[b],
 'effect child':lambda a,b:checksum(b),
 'local difference':lambda a,b:local[a]^local[b],
 'effect difference':lambda a,b:checksum(a)^checksum(b),
 'parent local^child effect':lambda a,b:local[a]^checksum(b),
 'parent effect^child local':lambda a,b:checksum(a)^local[b],
}
for name,lo,hi,plain in cases:
 S={a for a in syms if lo<=a<=hi and calls[a]}
 print(name, len(S),'internal')
 for direction in (plain,plain[::-1]):
  for label,method in methods.items():
   for restrict in (False,True):
    @lru_cache(None)
    def find(a,k):
     if k==len(direction):return ()
     if a not in calls:return None
     for b in calls[a]:
      if restrict and b not in S:continue
      if method(a,b)==direction[k]:
       suffix=find(b,k+1)
       if suffix is not None:return (a,b)+suffix
     return None
    hit=None
    for a in S:
     h=find(a,0)
     if h is not None:hit=h;break
    if hit:print('HIT',direction,label,restrict, [hex(a) for a in hit])
    find.cache_clear()
print('Finished')
