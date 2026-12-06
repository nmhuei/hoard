exec(open('82_verify_pairs.py').read().split('for t in range(400)')[0])
from pathlib import Path
OUT=Path('83_data.txt')
with OUT.open('w') as f:
 print(W,H,len(valid),3,file=f)
 print(' '.join(str(ord(c)) for c in valid),file=f)
 def dump(arr):
  y,x=np.where(arr)
  z=y*W+x
  print(len(z),' '.join(map(str,z)),file=f)
 dump(base)
 for i in range(9,12):
  for c in valid:dump(single(i,c))
 for i in range(9,11):
  for c in valid:
   for d in valid:dump(pair(i,c,d))
 # target observation mapped into larger sim coordinates
 t=np.zeros((H,W),dtype=bool)
 t[32:68,41:41+min(382,W-41)]=obs[:,:min(382,W-41)]
 dump(t)
print('written',OUT, OUT.stat().st_size)
