#!/usr/bin/env python3
"""Assess whether generated checksum functions retain observable plaintext information.

All findings are heuristic unless noted. In particular, byte-XOR collisions are NOT
valid platform flags and do not prove the binary generation process is identical.
"""
import re
import subprocess
from collections import Counter
from functools import reduce
from operator import xor
from pathlib import Path
import numpy as np
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from scipy.stats import chisquare, kstest

base = Path(__file__).resolve().parent
binary = base/'checksum'
data = binary.read_bytes()
syms={}
for match in re.finditer(r'^([0-9a-f]+) [tT] checksum::checksum_([0-9a-f]{40})_', subprocess.check_output(['nm','-C',str(binary)],text=True), re.M):
    syms[int(match.group(1), 16)] = match.group(2)
cs=Cs(CS_ARCH_X86,CS_MODE_64)
ops={};children={}
for addr in syms:
    local=0;refs=[]
    for ins in cs.disasm(data[addr-0x1000:addr-0x1000+160],addr):
        if ins.mnemonic=='ret':break
        if ins.mnemonic=='xor' and ins.op_str.startswith('byte ptr [rdi]'):
            local ^= int(ins.op_str.rsplit(',',1)[1],16)
        if ins.mnemonic=='not' and ins.op_str=='byte ptr [rdi]':
            local ^= 255
        if ins.mnemonic=='call':
            target=int(ins.op_str,16)
            if target in syms:refs.append(target)
    ops[addr]=local;children[addr]=refs

from functools import lru_cache
@lru_cache(None)
def eval_checksum(addr):return reduce(xor,[ops[addr]]+[eval_checksum(x) for x in children[addr]],0)
regions={
    'AZURE_API_KEY':(0x41840,0x52b00),
    'DB_PASSWORD':(0x52b10,0x5ae60),
    'MANS_BEST_FRIEND':(0x5ae70,0x5c5a0),
    'FLAG':(0x5c5b0,0x6aa00),
}
print('Functions:',len(syms))
print('Leaf-functions:',sum(not refs for refs in children.values()))
for name,(begin,end) in regions.items():
    nodes=sorted(a for a in syms if begin<=a<=end)
    body=nodes[:-50]
    deg=Counter(len(children[a]) for a in body if children[a])
    immediate=Counter(ops[a] for a in body if children[a])
    pdeg=chisquare([deg[n] for n in range(1,6)]).pvalue
    pbyte=chisquare([immediate[n] for n in range(256)]).pvalue
    print(f'{name:18} functions={len(nodes):4} checksum=0x{eval_checksum(end):02x} body-degree p={pdeg:.3f} body-XOR p={pbyte:.3f}')

leaf=[a for a in syms if not children[a]]
in_degree=Counter(b for a in syms for b in children[a])
id_norm=np.array([int(syms[a],16)/2**160 for a in leaf])
k=np.array([in_degree[a] for a in leaf])
transformed=1-(1-id_norm)**k
print('Leaf mean normalized ID:',id_norm.mean())
print('Leaf mean in-degree:',k.mean())
print('KS fit to minimum of k random IDs (not proof of identical-code folding):',kstest(transformed,'uniform').pvalue)

body='a'*24
for suffix in ['dy','ex']:
    candidate=f'FortID{{{body}{suffix}}}'
    print(f'EXAMPLE COLLISION (NOT a recovered flag): {candidate} len={len(candidate)} ascii_xor=0x{reduce(xor,candidate.encode(),0):02x}')
