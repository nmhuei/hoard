"""Test byte positions separated by constant function-count stride in binary storage order.
Use DOG as a control; no arbitrary variable drift or leaked private target used.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
R=[('DOG',0x5ae70,0x5c5a0,b'dog'),('FLAG',0x5c5b0,0x6aa00,b'FortID{')]
for name,lo,hi,pattern in R:
 for kind in ['local','effect']:
  for only_internal in [True,False]:
   B=sorted(a for a in syms if lo<=a<=hi and (not only_internal or calls[a]))
   s=bytes((local[a] if kind=='local' else checksum(a)) for a in B)
   hits=[]
   for reversed_ in [False,True]:
    s2=s[::-1] if reversed_ else s
    for stride in range(32,65):
     for offset in range(0,len(s2)-(len(pattern)-1)*stride):
      if all(s2[offset+stride*j]==c for j,c in enumerate(pattern)):
       hits.append((reversed_,stride,offset))
   print(name,kind,'internal_only',only_internal,'tested',len(s),'hits',hits[:15])
