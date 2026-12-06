#!/usr/bin/env python3
"""Compare generated checksum ELF files via name- and address-independent rooted DAG signatures."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import hashlib
import re
import subprocess
import sys
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

def fingerprints(path):
    binary=Path(path).read_bytes()
    symbols={}
    for line in subprocess.check_output(['nm','-C',str(path)],text=True).splitlines():
        m=re.search(r'^([0-9a-f]+) [tT] checksum::checksum_[0-9a-f]{40}_',line)
        if m:symbols[int(m[1],16)]=True
    section=subprocess.check_output(['readelf','-W','-S',str(path)],text=True)
    match=re.search(r'^\s*\[\s*\d+\]\s+\.text\s+PROGBITS\s+([0-9a-f]+)\s+([0-9a-f]+)',section,re.M)
    if not match:raise ValueError('Cannot locate ELF .text mapping')
    delta=int(match[1],16)-int(match[2],16)
    md=Cs(CS_ARCH_X86,CS_MODE_64); local={};edges={}
    for addr in symbols:
        immediate=0;targets=[];ended=False
        for ins in md.disasm(binary[addr-delta:addr-delta+256],addr):
            if ins.mnemonic=='ret':ended=True;break
            if ins.mnemonic=='xor' and ins.op_str.startswith('byte ptr [rdi]'):
                immediate^=int(ins.op_str.rsplit(',',1)[1],16)
            if ins.mnemonic=='not' and ins.op_str=='byte ptr [rdi]':
                immediate^=255
            if ins.mnemonic=='call':
                dest=int(ins.op_str,16)
                if dest in symbols:targets.append(dest)
        if not ended:raise ValueError('No ret at '+hex(addr))
        local[addr]=immediate;edges[addr]=tuple(targets)
    indegree=Counter(v for cs in edges.values() for v in cs)
    roots=[u for u in symbols if indegree[u]==0 and edges[u]]
    @lru_cache(None)
    def fingerprint(u):
        payload=bytes([local[u],len(edges[u])])+b''.join(bytes.fromhex(fingerprint(v)) for v in edges[u])
        return hashlib.sha256(payload).hexdigest()
    return len(symbols),sorted(fingerprint(u) for u in roots),Counter(fingerprint(u) for u in symbols)

def main():
    if len(sys.argv)!=3:
        print('Usage: python3 compare_generated_builds.py buildA/checksum buildB/checksum')
        return 2
    a,b=(fingerprints(Path(x).resolve()) for x in sys.argv[1:])
    print('Generated functions:',a[0],b[0])
    print('Root-graph fingerprints:')
    for x,y in zip(a[1],b[1]):print(x,'==',y,'MATCH' if x==y else 'DIFFERENT')
    print('Roots all match:',a[1]==b[1])
    print('All generated functions match by multiset:',a[2]==b[2])
    return 0
if __name__=='__main__':sys.exit(main())
