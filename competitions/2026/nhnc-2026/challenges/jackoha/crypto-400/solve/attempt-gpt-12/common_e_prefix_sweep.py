#!/usr/bin/env python3
import json, math, sys
rows=json.load(open('DATA/stage1_FULL_896_factorizations.json'))
pfx=[int(ch) for b in b'NHNC{' for ch in f'{b:08b}']
pfxbytes=list(b'NHNC{')
phis=[(r['p']-1)*(r['q']-1) for r in rows]
for limit in [100000]:
 hits=[]; near=[]; tested=0
 for e in range(3,limit+1,2):
  ms=[]; ok=True
  for i in range(40):
   if math.gcd(e,phis[i])!=1: ok=False; break
   ms.append(pow(rows[i]['c'],pow(e,-1,phis[i]),rows[i]['n']))
  if not ok: continue
  tested+=1
  for bit in range(64):
   bits=[(m>>bit)&1 for m in ms]
   d=sum(bits[i]!=pfx[i] for i in range(40)); d2=40-d
   if min(d,d2)<=2: near.append((min(d,d2),e,'bit',bit,1 if d2<d else 0,''.join(map(str,bits))))
  for off in range(8):
   bs=[(m>>(8*off))&255 for m in ms[:5]]
   if bs==pfxbytes: hits.append((e,'byte',off,bs))
   bs2=[((m>>(8*off))&255)^255 for m in ms[:5]]
   if bs2==pfxbytes: hits.append((e,'byte_xorff',off,bs2))
 print('limit',limit,'tested',tested,'hits',hits[:20],'near',len(near))
 for x in sorted(near)[:50]: print('NEAR',x)
