"""Exact algebraic reduction of each root into XOR contributions from code immediates.
Not an original-secret recovery method.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
roots={'AZURE_API_KEY':0x52b00,'DB_PASSWORD':0x5ae60,'MANS_BEST_FRIEND':0x5c5a0,'FLAG':0x6aa00}
for name,root in roots.items():
  nodes=nx.descendants(G,root)|{root}
  mult=Counter({root:1})
  for u in nx.topological_sort(G.subgraph(nodes)):
    for v in calls[u]:mult[v]+=mult[u]
  leaf=[u for u in nodes if not calls[u]]; nonleaf=[u for u in nodes if calls[u]]
  # Linear algebra over GF(2): each function's local xor immediate contributes iff it is executed an odd number of times.
  val_inner=0;val_leaf=0
  for u in nonleaf:
    if mult[u]&1:val_inner^=local[u]
  for u in leaf:
    if mult[u]&1:val_leaf^=local[u]
  print(f'{name:17s}  interior nodes={len(nonleaf):4d}  leaves={len(leaf):3d}  interior xor=0x{val_inner:02x}  leaves xor=0x{val_leaf:02x}  total=0x{val_inner^val_leaf:02x}')
  assert val_inner^val_leaf==checksum(root)
print('Full linear reduction verified')
