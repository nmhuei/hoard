#!/usr/bin/env python3
"""Directly emulate the VM prefix store phase for all challenges.

This focuses only on the table-initialization idiom (const/xor/store) and avoids
full handler execution.  It is deliberately conservative but exposes the live
crypto tables that later VMLOADs consume.
"""
from __future__ import annotations
from collections import defaultdict
from vm_utils import load_context
MASK=(1<<256)-1

STORE_OPS={1:{0x11f}, 2:{0x124,0x11f}, 3:{0x11e,0x11f}, 4:{0x12c,0x11f}}
LOAD_OPS={1:{0x120}, 2:{0x125,0x120}, 3:{0x120}, 4:{0x12d,0x120}}

def emulate_prefix(chal:int, limit:int=0x3000):
    code,meta,base,recs,const=load_context(chal)
    regs=[0]*0x400
    mem={}
    stores=[]
    # Linear prefix scan rather than full control-flow emulation.  The initial
    # caller-check branches only skip abort blocks, and all table stores are in
    # straight-line const/xor/store idioms; unknown ops are ignored but do not
    # invalidate already-computed constants.
    for pc in range(0, min(meta.pc_limit, limit), 16):
        y,fs,h=recs[pc//16]
        op=fs[0]
        if op==0x002:
            regs[fs[1]]=const(fs[6])
        elif op==0x003:
            regs[fs[1]]=(regs[fs[2]]+regs[fs[3]])&MASK
        elif op==0x004:
            regs[fs[1]]=1 if regs[fs[2]]==0 else 0
        elif op==0x005:
            regs[fs[1]]=regs[fs[2]]^regs[fs[3]]
        elif op==0x006:
            regs[fs[1]]=0xc0de
        elif op in (0x045,0x05c):
            regs[fs[1]]=regs[fs[2]] & (regs[fs[3]] if op==0x045 else regs[fs[4]])
        elif op in STORE_OPS.get(chal,set()):
            addr=regs[fs[2]]; val=regs[fs[3]]
            if addr < 0x100000:
                mem[addr]=val; stores.append((pc,op,addr,val))
        elif op in LOAD_OPS.get(chal,set()) and pc > 0x700:
            # first table loads mark the end of most prefix initialization
            pass
    return stores,mem,limit

def words32(v:int):
    b=v.to_bytes(32,'big')
    return [int.from_bytes(b[i:i+4],'big') for i in range(0,32,4)]

def ascii_hint(v:int):
    b=v.to_bytes(32,'big')
    return ''.join(chr(x) if 32<=x<127 else '.' for x in b).rstrip('.')

KNOWN={
    (0xd76aa478,0xe8c7b756,0x242070db,0xc1bdceee): 'MD5 K[0..3]',
    (0x243f6a88,0x85a308d3,0x13198a2e,0x03707344): 'Blowfish P[0..3]',
    (0x5a827999,0x6ed9eba1,0x8f1bbcdc,0xca62c1d6): 'SHA-1 K[0..3]',
    (0x637c777b,0xf26b6fc5,0x3001672b,0xfed7ab76): 'AES S-box[0..15]',
}

def main():
    for chal in range(1,5):
        stores,mem,stop=emulate_prefix(chal)
        print(f'=== challenge {chal}: {len(stores)} prefix stores, stopped at y={stop:#x}')
        for y,op,addr,val in stores[:40]:
            ws=tuple(words32(val)[:4])
            name=KNOWN.get(ws,'')
            s=ascii_hint(val)
            extra=(' '+name if name else '') + (f' ascii={s!r}' if s.strip('.') else '')
            print(f'y={y:06x} op={op:03x} mem[{addr:#06x}] = {val:064x}{extra}')
        if len(stores)>40:
            print(f'... {len(stores)-40} more stores')
        print()
if __name__=='__main__':
    main()
