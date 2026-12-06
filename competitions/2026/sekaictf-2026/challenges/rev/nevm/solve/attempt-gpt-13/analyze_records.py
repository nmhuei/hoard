#!/usr/bin/env python3
from pathlib import Path
import sys, collections
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-03'))
from meta_decode import extract_meta, init_evm_to_first_valid_boundary, decode_record

def main():
    for chal in range(1,5):
        code,meta=extract_meta(chal)
        base=init_evm_to_first_valid_boundary(chal,code,meta,b'\0'*16,max_steps=50000000)
        n=meta.pc_limit//16
        ops=collections.Counter(); f7=collections.defaultdict(collections.Counter); examples={}
        for idx in range(n):
            y=idx*16
            v,off,fs,h=decode_record(code,base,meta,y)
            op=fs[0]; ops[op]+=1; f7[op][fs[7]]+=1; examples.setdefault(op,(y,fs,h))
        print('=== chal',chal,'n',n,'unique ops',len(ops),'limit',hex(meta.pc_limit))
        print('top ops:', ' '.join(f'{op:03x}:{cnt}' for op,cnt in ops.most_common(30)))
        print('all ops:', ' '.join(f'{op:03x}' for op in sorted(ops)))
        print('rare:', ' '.join(f'{op:03x}:{cnt}' for op,cnt in sorted(ops.items(), key=lambda x:x[1])[:40]))
        # print f7 variants for top/branch ops
        for op in sorted(ops):
            if op in (2,4,5,6,7,8,9,0xa,0xb,0xc,0x11f,0x120,0x121) or ops[op] > 2000 or len(f7[op])>4:
                y,fs,h=examples[op]
                variants=','.join(f'{k:04x}:{v}' for k,v in f7[op].most_common(8))
                print(f' op {op:03x} cnt={ops[op]} ex_y={y:06x} h={h:08x} f={" ".join(f"{x:04x}" for x in fs)} f7={variants}')
        print()
if __name__=='__main__': main()
