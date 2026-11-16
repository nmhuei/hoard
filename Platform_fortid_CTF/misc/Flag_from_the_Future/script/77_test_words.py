exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
words=['R3','R3v','R3w','R3V','R3W','R3v3','R3v3r','R3v3rs','R3v3rs3','R3w1','R3w1nd','R3W1ND','R3turn','R3w1nd_','R3wind','R3play','R3s3t','R3wr1t3','R3tUrN']
for t in words:
 a=forward('FortID{'+t)
 d=np.count_nonzero(a!=obs,axis=0)
 bad=np.flatnonzero(d)
 print(t,'first',int(bad[0]) if bad.size else 'match','safe',safe_end(7+len(t)),'mis_safe',int(d[:safe_end(7+len(t))].sum()),'mis_130',int(d[:130].sum()))
