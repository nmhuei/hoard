exec(open('78_build_bitmaps.py').read().split('for trial')[0])
valid=[c for c in ABC if c not in 'ij']
from functools import lru_cache
@lru_cache(None)
def single(i,c):return bitmap('FortID{R3'+' '*(i-9)+c)&~base
@lru_cache(None)
def pair(i,c,d):
 z=bitmap('FortID{R3'+' '*(i-9)+c+d)
 return z^(base|single(i,c)|single(i+1,d))
for t in range(400):
 c,d,e=random.choices(valid,k=3)
 v=base|single(9,c)|single(10,d)|single(11,e)
 v^=pair(9,c,d)
 v^=pair(10,d,e)
 s='FortID{R3'+c+d+e
 truth=bitmap(s)
 if not np.array_equal(v,truth):
  y,x=np.where(v!=truth)
  print('PAIR FAIL',s, 'n',len(x),'x',np.unique(x));break
else:print('PAIR COMPOSITE SUCCEEDED ALL 400')
