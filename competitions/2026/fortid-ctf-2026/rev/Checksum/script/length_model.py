#!/usr/bin/env python3
"""Infer candidate plaintext lengths under the proposed ~50 funcs/character plus 50 wrappers model.

A statistical heuristic, NOT a verified secret length decoder.
"""
exec(open('spine_probe.py').read().split('for root,name')[0])
regions=[('AZURE_API_KEY',0x41840,0x52b00),('DB_PASSWORD',0x52b10,0x5ae60),('MANS_BEST_FRIEND',0x5ae70,0x5c5a0),('FLAG',0x5c5b0,0x6aa00)]
print('Region               Retained   Closest L    Predicted  Residual  Relative-error')
for name,lo,hi in regions:
    n=len([x for x in syms if lo<=x<=hi])
    rank=sorted(range(1,101),key=lambda L:abs(n-50*(L+1)))
    L=rank[0];pred=50*(L+1)
    print(f'{name:20s} {n:6d} {L:11d} {pred:11d} {n-pred:9d} {100*(n-pred)/pred:9.2f}%')
