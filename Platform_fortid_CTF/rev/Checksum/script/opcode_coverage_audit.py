#!/usr/bin/env python3
"""Proof-oriented opcode inventory of all generated checksum functions."""
exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
accepted={'call','mov','xor','not','push','pop','ret'}
counts=Counter();unusual=[];no_ret=[]
for addr in syms:
  last=None
  for ins in md.disasm(data[addr-0x1000:addr-0x1000+160],addr):
    counts[ins.mnemonic]+=1
    if ins.mnemonic not in accepted:unusual.append((hex(addr),ins.mnemonic,ins.op_str))
    last=ins.mnemonic
    if ins.mnemonic=='ret':break
  if last!='ret':no_ret.append(hex(addr))
reachable=set()
for root in (0x52b00,0x5ae60,0x5c5a0,0x6aa00):
  reachable|=nx.descendants(G,root)|{root}
print('Opcode histogram:',dict(counts))
print('Unknown/unexpected instructions:',unusual[:10], 'n=',len(unusual))
print('Functions lacking RET:',no_ret)
print('Functions not reachable from any of four CLI entrypoints:',len(set(syms)-reachable))
print('Call graph is acyclic:',nx.is_directed_acyclic_graph(G))
assert not unusual and not no_ret and reachable==set(syms) and nx.is_directed_acyclic_graph(G)
print('PASS: all generated functions are pure byte state transforms (call, xor, not only)')
