#!/usr/bin/env python3
import re, subprocess, collections
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
import networkx as nx
data = open('checksum','rb').read()
syms = {}
for ln in subprocess.check_output(['nm','-C','-n','checksum'], text=True).splitlines():
    m=re.match(r'([0-9a-f]+) [tT] checksum::checksum_([0-9a-f]{40})_',ln)
    if m: syms[int(m.group(1),16)] = m.group(2)
print('nodes',len(syms))
md=Cs(CS_ARCH_X86,CS_MODE_64)
G=nx.DiGraph()
values,ops,others={},{},collections.Counter()
for addr,h in syms.items():
    # functions aligned 16bytes, never > 160
    instr=list(md.disasm(data[addr-0x1000:addr-0x1000+160],addr))
    instr=instr[:next((i+1 for i,x in enumerate(instr) if x.mnemonic=='ret'),len(instr))]
    c=[]; x=[]; n=[]
    for ins in instr:
        if ins.mnemonic=='call':
            target=int(ins.op_str,16)
            if target in syms: c.append(target)
            else: others['external_call']+=1
        elif ins.mnemonic=='xor' and 'byte ptr [rdi]' in ins.op_str:
            x.append(int(ins.op_str.split(',')[1],16))
        elif ins.mnemonic not in ('ret','push','pop','mov','nop'): n.append(ins.mnemonic+' '+ins.op_str)
    values[addr]=x
    ops[addr]=n
    G.add_node(addr)
    for t in c: G.add_edge(addr,t)
print('call counts',collections.Counter(dict(G.out_degree()).values()))
print('xor count',collections.Counter(len(x) for x in values.values()))
print('other instructions',collections.Counter(i for a in ops.values() for i in a).most_common(30))
print('unknown calls',others)
print('DAG?',nx.is_directed_acyclic_graph(G))
for root in [0x52b00,0x5c5a0,0x5ae60,0x6aa00]:
    vis=nx.descendants(G,root)|{root}
    h=G.subgraph(vis)
    flattened=[]
    def walk(u):
        flattened.extend(values[u])
        for v in G.successors(u): walk(v)
    walk(root)
    print('root',hex(root),'nodes=',len(vis),'edges=',h.number_of_edges(),'height=',nx.dag_longest_path_length(h),'executed_xors=',len(flattened),'xor=',hex(__import__('functools').reduce(int.__xor__,flattened,0)), 'initial bytes',bytes(flattened[:70]).hex())
    print('  degree distribution',collections.Counter(dict(h.out_degree()).values()),'repeated nodes',len(flattened)-len(vis),'in-degree>=2',sum(1 for _,n in h.in_degree if n>=2))
print('global unreachables',len(set(syms)-set().union(*(nx.descendants(G,r)|{r} for r in [0x52b00,0x5c5a0,0x5ae60,0x6aa00]))))
print('direction',collections.Counter('older' if y<x else 'newer' for x,y in G.edges()))
for root in [0x52b00,0x5c5a0,0x5ae60,0x6aa00]:
 vis=nx.descendants(G,root)|{root}; h=G.subgraph(vis)
 height={u:0 for u in nx.topological_sort(h)}
 for u in reversed(list(nx.topological_sort(h))): height[u]=max([height[v]+1 for v in h.successors(u)] or [0])
 print('HEIGHS',hex(root),sorted(collections.Counter(height.values()).items()))
 for lvl in [0,1,2,3,4,5,10,20,30,40,48,49,50]:
  lev=[u for u in h if height[u]==lvl]
  degrees=collections.Counter(h.out_degree(u) for u in lev)
  print(' level',lvl, 'n',len(lev),'degrees',degrees,'samplexor',[(hex(u),values[u]) for u in lev[:3]])
leaves=[u for u in G if G.out_degree(u)==0]
print('GLOBAL leaves',len(leaves),'unique xor',len(set(tuple(values[u]) for u in leaves)),'all xor leaves',collections.Counter(tuple(values[u]) for u in leaves).most_common(20))
