#!/usr/bin/env python3
from pathlib import Path
import sys, re
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-03'))
from meta_decode import extract_meta, init_evm_to_first_valid_boundary, decode_record
from nevm_evm import MASK, EVM, make_calldata

def extract_op2_const_params(code, op2_handler):
    # Find PUSH32 D MUL PUSH32 B after const table MLOAD in op 2 handler.
    p=op2_handler
    # after JUMPDEST and some address arithmetic: locate first MLOAD then PUSH32 ... MUL PUSH32
    end=min(len(code), p+0x120)
    pos=code.find(b'\x51',p,end) # first MLOAD
    if pos<0: raise ValueError('no MLOAD')
    q=pos+1
    while q<end-70:
        if code[q]==0x90 and code[q+1]==0x7f and code[q+34]==0x02 and code[q+35]==0x7f:
            D=int.from_bytes(code[q+2:q+34],'big')
            B=int.from_bytes(code[q+36:q+68],'big')
            return D,B
        q+=1
    # fallback: first PUSH32 followed by MUL after pos
    for q in range(pos,end-70):
        if code[q]==0x7f and code[q+33]==0x02 and code[q+34]==0x7f:
            return int.from_bytes(code[q+1:q+33],'big'), int.from_bytes(code[q+35:q+67],'big')
    raise ValueError('not found')

def load_context(chal=1, pt=b'\0'*16):
    code,meta=extract_meta(chal)
    base=init_evm_to_first_valid_boundary(chal, code, meta, pt, max_steps=50000000)
    # get op2 handler from first op2 record
    op2h=None
    recs=[]
    for y in range(0,meta.pc_limit,16):
        _,_,fs,h=decode_record(code,base,meta,y)
        recs.append((y,fs,h))
        if fs[0]==2 and op2h is None: op2h=h
    D,B=extract_op2_const_params(code,op2h)
    def const(i):
        return (int(base.mload(0x3000+32*i)) ^ ((i*D)&MASK) ^ B) & MASK
    return code,meta,base,recs,const

if __name__=='__main__':
    for chal in range(1,5):
        code,meta,base,recs,const=load_context(chal)
        print('chal',chal,'const D/B',hex(extract_op2_const_params(code,next(h for y,fs,h in recs if fs[0]==2))[0]),hex(extract_op2_const_params(code,next(h for y,fs,h in recs if fs[0]==2))[1]))
        for i in range(8): print(i,hex(const(i)))
