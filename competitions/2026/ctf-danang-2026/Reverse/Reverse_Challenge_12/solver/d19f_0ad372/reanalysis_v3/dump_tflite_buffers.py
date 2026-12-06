#!/usr/bin/env python3
import struct, re, math
from pathlib import Path
p=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/validator_d19f.tflite')
b=p.read_bytes()
def u8(p): return b[p]
def u16(p): return struct.unpack_from('<H', b, p)[0]
def u32(p): return struct.unpack_from('<I', b, p)[0]
def i32(p): return struct.unpack_from('<i', b, p)[0]
def vt(obj): return obj - i32(obj)
def field_pos(obj, field):
    v=vt(obj)
    if 4+2*field>=u16(v): return None
    off=u16(v+4+2*field)
    return obj+off if off else None
def scalar_u32(obj, field, default=0):
    p=field_pos(obj,field); return default if p is None else u32(p)
def vec_start(fp): return fp + u32(fp)
def table_vec(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=vec_start(fp); n=u32(vs); out=[]
    for i in range(n):
        ep=vs+4+4*i; out.append(ep+u32(ep))
    return out
def bytes_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return b''
    vs=vec_start(fp); n=u32(vs)
    return b[vs+4:vs+4+n]
def string_at_field(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return None
    sp=fp+u32(fp); n=u32(sp)
    return b[sp+4:sp+4+n].decode('utf-8','replace')
r=u32(0)
print('file_size',len(b),'magic',b[4:8])
print('model_description', string_at_field(r,1))
print('version', scalar_u32(r,0))
# schema fields: operator_codes=1, subgraphs=2, description=3, buffers=4, metadata_buffer=5, metadata=6, signature_defs=7
bufs=table_vec(r,4)
metas=table_vec(r,6)
print('buffers',len(bufs),'metadata',len(metas))
for mi,m in enumerate(metas):
    name=string_at_field(m,0)
    bufidx=scalar_u32(m,1,999999)
    print('metadata',mi,'name=',name,'buffer=',bufidx)
for bi,buf in enumerate(bufs):
    data=bytes_vec(buf,0)
    print('\nBUFFER',bi,'len',len(data))
    if data:
        strs=re.findall(rb'[ -~]{4,}', data)
        if strs:
            print(' strings:', [s.decode('latin1') for s in strs[:20]])
        if len(data)%4==0:
            vals=struct.unpack('<'+'f'*(len(data)//4), data)
            finite=[x for x in vals if math.isfinite(x)]
            if finite:
                print(' f32 first:', [round(x,9) for x in finite[:16]], 'min',round(min(finite),9),'max',round(max(finite),9))
        print(' hex:', data[:64].hex())
