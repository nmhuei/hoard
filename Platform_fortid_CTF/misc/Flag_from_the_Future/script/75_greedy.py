exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
import time
s='FortID{'
for n in range(35):
    if s.endswith('}'):break
    results=[]
    cutoff=safe_end(len(s)+1)
    for c in CHARS:
        a=forward(s+c)
        diff=np.count_nonzero(a!=obs,axis=0)
        first=int(np.flatnonzero(diff)[0]) if diff.any() else 382
        m_safe=int(diff[:cutoff].sum())
        m_extra=int(diff[:min(382,cutoff+15)].sum())
        results.append((m_safe,-first,m_extra,c))
    results.sort()
    print('POS',len(s),'txt',s,'safe',cutoff,'top',[(c,-f,mi,ex) for mi,f,ex,c in results[:8]],flush=True)
    pick=results[0]
    if pick[0]>0:
       print('NONZERO SAFE: STOP',flush=True);break
    s+=pick[3]
print('GREEDY',s,flush=True)
