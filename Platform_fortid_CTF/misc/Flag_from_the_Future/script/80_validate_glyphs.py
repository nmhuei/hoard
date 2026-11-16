exec(open('78_build_bitmaps.py').read().split('for trial')[0])
for c in ABC:
 t=bitmap('FortID{R3'+c)
 m=int(np.logical_and(base,~t).sum())
 if m:print('changed base',repr(c),m)
valid=[c for c in ABC if not np.logical_and(base,~bitmap('FortID{R3'+c)).any()]
print('VALID',len(valid),''.join(valid))
for trial in range(200):
 s='FortID{R3'+''.join(random.choice(valid) for j in range(3))
 a=base.copy()
 for j,c in enumerate(s[9:]):a|=bitmap('FortID{R3'+' '*j+c)&~base
 if not np.array_equal(a,bitmap(s)):
  print('FAILED',s,int((a!=bitmap(s)).sum()));break
else:print('ADDITIVITY VERIFIED')
