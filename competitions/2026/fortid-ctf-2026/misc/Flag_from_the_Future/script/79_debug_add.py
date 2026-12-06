exec(open('78_build_bitmaps.py').read().split('for trial')[0])
s='FortID{R30iW'
A=bitmap(s)
print('full',s,np.where(A)[1].min(),np.where(A)[1].max())
q=base.copy()
for j,c in enumerate(s[9:]):
 z=bitmap('FortID{R3'+' '*j+c)
 zz=z&~base
 y,x=np.where(zz)
 print('char',j,c,'bbox',x.min(),x.max(),y.min(),y.max(), 'count',len(x))
 q|=zz
 y2,x2=np.where(A&~q)
 print('remaining',len(x2), 'ranges', (x2.min(),x2.max()) if len(x2) else None)
y,x=np.where(q!=A)
print('different',len(x), 'range',x.min(),x.max(), 'unique x',np.unique(x))
