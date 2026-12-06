#!/usr/bin/env python3
import re, base64, pickle, pickletools, hashlib, json, struct, math
from pathlib import Path
text=Path('README.md').read_text()
pairs=[]
for m in re.finditer(r'SAMPLE (\d+): digest=([0-9a-f]{64})\s+\s*b64\(pickle\)=([A-Za-z0-9+/=]+)', text):
    i=int(m.group(1)); d=m.group(2); b64=m.group(3); raw=base64.b64decode(b64)
    obj=pickle.loads(raw)
    pairs.append((i,d,b64,raw,obj))
print('pairs',len(pairs))
for i,d,b64,raw,obj in pairs:
    print('\nSAMPLE',i,'len raw',len(raw),'len b64',len(b64),'digest',d)
    for k,v in obj.items():
        print(' ',k,repr(v))
    print('sha256(raw)',hashlib.sha256(raw).hexdigest())
    print('sha256(b64)',hashlib.sha256(b64.encode()).hexdigest())
    # dump selected floats as hex
    for k in ['startedAt','lastUpdate','lastFatigueUpdate','lastClickAt','nextEventRoll','cucumbers','totalHarvested','fatigue']:
        if k in obj and isinstance(obj[k], float): print('  float',k, obj[k], obj[k].hex(), struct.pack('>d', obj[k]).hex())
