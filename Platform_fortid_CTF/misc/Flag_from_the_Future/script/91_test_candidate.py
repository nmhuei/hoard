exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
for s in ['FortID{R3al_L1f3_H45_N0_R3w1nd_Bu770n}', 'FortID{R3al_L1f3_H45_N0_R3w1nd_Bu77on}', 'FortID{R3al_L1f3_H45_N0_R3w1nd_Bu7t0n}', 'FortID{R3al_L1f3_H45_N0_R3w1nd_Bu7Ton}']:
 a=forward(s)
 diff=a!=obs
 bad=np.flatnonzero(diff.any(axis=0))
 print(s,'first',int(bad[0]) if len(bad) else 382,'ERROR',int(diff.sum()),'expected live',int(a.sum()), 'obs live',int(obs.sum()))
