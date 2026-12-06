#!/usr/bin/env python3
from __future__ import annotations
import base64, binascii, json, pickle, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
# Robust sample extraction line-by-line
lines=(ROOT/'README.md').read_text(encoding='utf-8', errors='replace').splitlines()
samples=[]
for i,line in enumerate(lines):
    m=re.search(r'SAMPLE\s+(\d+):\s*digest=([0-9a-f]{64})', line)
    if m:
        idx,dig=m.group(1),m.group(2)
        b64=''
        for j in range(i+1,min(i+4,len(lines))):
            m2=re.search(r'b64\(pickle\)=([A-Za-z0-9+/=_-]+)', lines[j])
            if m2: b64=m2.group(1); break
        samples.append((idx,dig,b64))
print('README samples',len(samples))
for idx,dig,b64 in samples:
    raw=base64.b64decode(b64)
    obj=pickle.loads(raw)
    print('\nSAMPLE',idx,'digest',dig,'rawlen',len(raw),'b64len',len(b64))
    for k,v in obj.items():
        print(' ',k,repr(v))
# Save full hex blobs one could replay to live (body bytes are ASCII hex of b64+digest)
out=[]
for idx,dig,b64 in samples:
    save=(b64+dig).encode().hex()
    out.append((idx,save))
(Path(__file__).parent/'sample_saves.txt').write_text('\n'.join(f'SAMPLE {i} {s}' for i,s in out)+'\n')
print('\nwrote sample_saves.txt')
# generic scan all text files for long hex strings that decode to b64+digest
print('\n[long hex scan]')
for p in ROOT.rglob('*'):
    if p.is_file() and p.stat().st_size < 2_000_000:
        txt=p.read_text('utf-8',errors='ignore')
        found=0
        for m in re.finditer(r'(?<![0-9a-fA-F])([0-9a-fA-F]{200,})(?![0-9a-fA-F])', txt):
            h=m.group(1)
            try:
                dec=bytes.fromhex(h)
            except Exception:
                continue
            if len(dec)>80 and re.fullmatch(rb'[A-Za-z0-9+/=]+[0-9a-f]{64}',dec):
                print(p.relative_to(ROOT), 'offset', m.start(), 'hexlen', len(h), 'decoded_tail_digest', dec[-64:].decode())
                found+=1
        if found: print(' found', found)
