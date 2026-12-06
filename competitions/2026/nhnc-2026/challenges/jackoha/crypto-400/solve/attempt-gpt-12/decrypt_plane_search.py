import json, math, itertools, re
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
# derive m for e list
exps=[3,5,7,11,13,17,19,23,29,31,37,41,43,67,257,607,1337,6767,31337,65537,65539,65521]
fields_base=['c','n','p','q']
for e in exps:
    ms=[]; ok=True
    for r in rows:
        phi=(r['p']-1)*(r['q']-1)
        if math.gcd(e,phi)!=1:
            ms.append(None); ok=False
        else:
            ms.append(pow(r['c'],pow(e,-1,phi),r['n']))
    if sum(m is not None for m in ms)<800: continue
    orders={'file':list(range(896)),'rev':list(range(895,-1,-1))}
    for f in fields_base:
        orders['by_'+f]=sorted(range(896),key=lambda i:(rows[i][f],i)); orders['by_'+f+'_desc']=list(reversed(orders['by_'+f]))
    # if partial, skip Nones with placeholder? we'll use 0 bits/bytes maybe
    streams=[]
    for plane in range(8):
        streams.append((f'byte{plane}', [((m>>(8*plane))&255) if m is not None else 0 for m in ms]))
        streams.append((f'byte{plane}_hiorder', [((m>>(8*(7-plane)))&255) if m is not None else 0 for m in ms]))
    for bit in range(64):
        streams.append((f'bit{bit}', [((m>>bit)&1) if m is not None else 0 for m in ms]))
    for sname,arr in streams:
        for oname,idx in orders.items():
            seq=[arr[i] for i in idx]
            # bytes direct
            if max(seq)>1:
                for trans in ['raw','xorff','mod95']:
                    if trans=='raw': bs=bytes([x&255 for x in seq])
                    elif trans=='xorff': bs=bytes([(x^255)&255 for x in seq])
                    else: bs=bytes([32+(x%95) for x in seq])
                    if b'NHNC{' in bs:
                        print('BYTEHIT',e,sname,oname,trans,bs.find(b'NHNC{'),bs[bs.find(b'NHNC{'):bs.find(b'NHNC{')+100])
            else:
                bits=seq
                for inv in [0,1]:
                  b=[x^inv for x in bits]
                  for w in [7,8]:
                    for lsb in [0,1]:
                        out=[]
                        for i in range(0,len(b)-w+1,w):
                            chunk=b[i:i+w]
                            if lsb: chunk=chunk[::-1]
                            val=0
                            for z in chunk: val=(val<<1)|z
                            out.append(val)
                        bs=bytes(out)
                        if b'NHNC{' in bs:
                            print('BITHIT',e,sname,oname,inv,w,lsb,bs.find(b'NHNC{'),bs[bs.find(b'NHNC{'):bs.find(b'NHNC{')+100])
