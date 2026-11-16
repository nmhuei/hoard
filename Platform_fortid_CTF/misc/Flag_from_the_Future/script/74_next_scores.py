exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
s='FortID{'
rs=[]
for c in CHARS:
 a=forward(s+c)
 dif=(a!=obs).sum(0).cumsum()
 row=[int(dif[x-1]) for x in (65,70,75,80,85,90,100,110)]
 rs.append((c,row))
for i,x in enumerate((65,70,75,80,85,90,100,110)):
 print('X',x,':',sorted(((v[i],c) for c,v in rs))[:20])
