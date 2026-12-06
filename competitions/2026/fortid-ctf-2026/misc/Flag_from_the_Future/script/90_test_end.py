exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
base='FortID{R3al_L1f3_H45_N0_R3w1nd_B'
for tail in ['u7}','u7_}','u7_1}','u7_7}','u7_0}','u7_4}','u7_5}','u7_3}','u7_Th3}','u7_1T}','u7_5}','u7_D0}','u7_L1f3}','u7_R3s7ar7}','u7_B3tt3r}','u7_N0_3sc4p3}']:
 s=base+tail
 a=forward(s)
 d=(a!=obs)
 x=np.flatnonzero(d.any(0))
 print(s,'len',len(s),'first',x[0] if len(x) else 382,'total',d.sum(), 'right>=300',d[:,300:].sum())
