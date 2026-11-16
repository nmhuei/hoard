exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
R=[('DOG',0x5ae70,0x5c5a0,b'dog'),('FLAG',0x5c5b0,0x6aa00,b'FortID{')]
for name,lo,hi,word in R:
 A=sorted(a for a in syms if lo<=a<=hi and calls[a])
 print('\n',name,'internal',len(A))
 for n in [35,40,45,48,50,52,55,60]:
  for backwards in [False,True]:
   for offset in [0,10,25,40]:
    blocks=[]
    B=A[::-1] if backwards else A
    for i,c in enumerate(word):
     aa=B[offset+i*n:offset+(i+1)*n]
     if len(aa)<n:break
     vals=Counter(local[x] for a in aa for x in calls[a] if not calls[x])
     blocks.append((chr(c),vals[c],len(vals),len(aa),vals.most_common(3)))
    if len(blocks)==len(word):
     score=sum(v for _,v,_,_,_ in blocks)
     print(f'n={n} rev={backwards} offset={offset} score={score} counts=',[(c,v) for c,v,*_ in blocks])
