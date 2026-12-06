#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-05'))
from vm_utils import load_context
MASK=(1<<256)-1

def emulate(chal):
    code,meta,base,recs,const=load_context(chal)
    regs=[0]*0x300; mem={}; pc=0; seen=0
    while pc < meta.pc_limit:
        y,fs,h=recs[pc//16]; op=fs[0]
        def r(i): return regs[i]
        def w(i,v): regs[i]=v&MASK
        # print current for early
        if op==0x002: w(fs[1], const(fs[6])); pc+=16
        elif op==0x003: w(fs[1], r(fs[2]) + r(fs[3])); pc+=16
        elif op==0x004: w(fs[1], 1 if r(fs[2])==0 else 0); pc+=16
        elif op==0x005: w(fs[1], r(fs[2]) ^ r(fs[3])); pc+=16
        elif op==0x006: w(fs[1], 0xc0de); pc+=16
        elif op==0x007:
            pc = r(fs[2]) if r(fs[3]) != 0 else pc+16
        elif op==0x00c:
            print('abort at',hex(pc)); break
        elif op in (0x045,0x05c):
            # guessed AND family uses f2 and f3 or f2 and f4? for f5c actual must be f2&f4
            if op==0x045: w(fs[1], r(fs[2]) & r(fs[3]))
            else: w(fs[1], r(fs[2]) & r(fs[4]))
            pc+=16
        elif op==0x11f:
            mem[r(fs[2])]=r(fs[3]); print(f'mstore y={pc:06x} addr={r(fs[2]):x} val={r(fs[3]):064x}')
            pc+=16; seen+=1
            if pc>=0x700: break
        else:
            print('unknown',hex(pc),f'op {op:03x}',fs); break
    print('stopped pc',hex(pc),'seen stores',seen)
    # find known const patterns
    for a,v in sorted(mem.items()): print(f'{a:05x}: {v:064x}')
if __name__=='__main__': emulate(int(sys.argv[1]) if len(sys.argv)>1 else 1)
