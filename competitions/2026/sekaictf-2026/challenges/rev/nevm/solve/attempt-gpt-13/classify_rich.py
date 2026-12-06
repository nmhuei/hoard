#!/usr/bin/env python3
import sys,time,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-03'))
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-04'))
from meta_decode import extract_meta, init_evm_to_first_valid_boundary, decode_record
from probe_one import one_step, dec_reg
from nevm_evm import MASK

def sx(x): x &= MASK; return x-(1<<256) if x>>255 else x
def u(x): return x&MASK
def byte_val(v,i): return 0 if i>=32 else (v>>(8*(31-i)))&0xff
def sar(v,sh):
    if sh>=256: return MASK if (v>>255)&1 else 0
    return u(sx(v)>>sh)

def cand(vals):
    names=[]
    labels=['a','b','c','d']
    xs=dict(zip(labels, vals))
    def add(n,v): names.append((n,u(v)))
    for n,x in xs.items():
        add('copy_'+n,x); add('iszero_'+n,1 if x==0 else 0); add('not_'+n,MASK^x)
    for n1,n2 in itertools.permutations(labels,2):
        x=xs[n1]; y=xs[n2]
        add(f'add_{n1}{n2}',x+y); add(f'sub_{n1}{n2}',x-y); add(f'mul_{n1}{n2}',x*y)
        add(f'and_{n1}{n2}',x&y); add(f'or_{n1}{n2}',x|y); add(f'xor_{n1}{n2}',x^y)
        add(f'eq_{n1}{n2}',1 if x==y else 0); add(f'lt_{n1}{n2}',1 if x<y else 0); add(f'gt_{n1}{n2}',1 if x>y else 0)
        add(f'slt_{n1}{n2}',1 if sx(x)<sx(y) else 0); add(f'sgt_{n1}{n2}',1 if sx(x)>sx(y) else 0)
        add(f'div_{n1}{n2}',0 if y==0 else x//y); add(f'mod_{n1}{n2}',0 if y==0 else x%y)
        add(f'shl_{n1}{n2}',0 if y>=256 else x<<y); add(f'shr_{n1}{n2}',0 if y>=256 else x>>y); add(f'sar_{n1}{n2}',sar(x,y)); add(f'byte_{n1}{n2}',byte_val(x,y))
    # common ternary bitwise/mux-ish
    for n1,n2,n3 in itertools.permutations(labels,3):
        x=xs[n1]; y=xs[n2]; z=xs[n3]
        add(f'xor3_{n1}{n2}{n3}',x^y^z)
        add(f'andor_{n1}{n2}{n3}',(x&y)|((MASK^x)&z)) # md5 F x? y:z
        add(f'md5g_{n1}{n2}{n3}',(x&z)|(y&(MASK^z)))
        add(f'choose2_{n1}{n2}{n3}',y ^ (x & (z ^ y)))
        add(f'md5i_{n1}{n2}{n3}',y ^ (x | (MASK^z)))
    return names

TESTS=[
 (0x12345678,0x9abcdef0,5,31),
 (0xff00,0x0f0f,8,3),
 (0,1,0xffffffff,0x80),
 (0x0102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f20,5,17,11),
 ((1<<255)|0x1234,0x10,0x20,0xffff),
]
SPECIAL={2,6,7,8,9,10,0xb,0xc,0x11f,0x120,0x121}

def main():
    start=int(sys.argv[1],0) if len(sys.argv)>1 else 0
    end=int(sys.argv[2],0) if len(sys.argv)>2 else 0x122
    code,meta=extract_meta(1)
    base=init_evm_to_first_valid_boundary(1,code,meta,b'\0'*16,max_steps=50000000)
    examples={}
    for y in range(0,meta.pc_limit,16):
        _,_,fs,h=decode_record(code,base,meta,y); examples.setdefault(fs[0],[]).append((y,fs,h))
    for op in sorted(examples):
        if not(start<=op<end): continue
        exs=examples[op]
        # select best non-aliased and with sources not 1 if possible
        y,fs,h=next(((y,fs,h) for y,fs,h in exs if fs[1] not in fs[2:6] and len(set(fs[2:6]))==4 and all(x!=1 for x in fs[2:6])),
                    next(((y,fs,h) for y,fs,h in exs if fs[1] not in fs[2:6]), exs[0]))
        if op in SPECIAL:
            print(f'{op:03x} SPECIAL n={len(exs)} y={y:06x} fs='+' '.join(f'{x:04x}' for x in fs), flush=True); continue
        dest,s2,s3,s4,s5=fs[1],fs[2],fs[3],fs[4],fs[5]
        poss=None; outs=[]; t0=time.time(); err=None
        try:
            for ti,vals4 in enumerate(TESTS):
                vals={}
                for r,v in ((s2,vals4[0]),(s3,vals4[1]),(s4,vals4[2]),(s5,vals4[3])):
                    vals.setdefault(r,v)
                vals.setdefault(dest,0xdeadbeef+ti)
                e,yy,rr=one_step(base,code,meta,y,vals)
                got=dec_reg(e,dest); outs.append(got)
                actual=(vals.get(s2,0),vals.get(s3,0),vals.get(s4,0),vals.get(s5,0))
                names={n for n,v in cand(actual) if v==got}
                poss=names if poss is None else poss & names
            p=sorted(poss)[:12]
            more='' if len(poss)<=12 else f'...+{len(poss)-12}'
            print(f'{op:03x} poss={p}{more} outs='+' '.join(hex(x) for x in outs)+f' n={len(exs)} y={y:06x} h={h:08x} fs='+' '.join(f'{x:04x}' for x in fs)+f' dt={time.time()-t0:.3f}', flush=True)
        except Exception as ex:
            print(f'{op:03x} EXC {type(ex).__name__}:{ex} outs='+' '.join(hex(x) for x in outs)+f' n={len(exs)} y={y:06x} h={h:08x} fs='+' '.join(f'{x:04x}' for x in fs)+f' dt={time.time()-t0:.3f}', flush=True)
if __name__=='__main__': main()
