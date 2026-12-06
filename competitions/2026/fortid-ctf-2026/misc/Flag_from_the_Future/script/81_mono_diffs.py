exec(open('78_build_bitmaps.py').read().split('for trial')[0])
s='FortID{R3WM4'
a=base.copy()
for j,c in enumerate(s[9:]):a|=bitmap('FortID{R3'+' '*j+c)&~base
b=bitmap(s)
ys,xs=np.where(a!=b)
print('font char adv',font.getlength('W'),font.getlength('M'),font.getlength('WM'))
print('diff:',list(zip(xs,ys)))
for j,c in enumerate(s[9:]):
 v=bitmap(s[:9+j+1]);vv=bitmap(s[:9+j]);zs=np.where(v!=vv)
 print('actual glyph',j,c,'x range',min(zs[1]),max(zs[1]),'n',len(zs[1]))
