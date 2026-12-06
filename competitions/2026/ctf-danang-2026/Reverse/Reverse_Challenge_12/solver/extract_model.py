#!/usr/bin/env python3
import struct, math, itertools
from pathlib import Path
import numpy as np

b = Path('validator.tflite').read_bytes()

def u8(p): return b[p]
def u16(p): return struct.unpack_from('<H', b, p)[0]
def u32(p): return struct.unpack_from('<I', b, p)[0]
def i32(p): return struct.unpack_from('<i', b, p)[0]

def vt(obj): return obj - i32(obj)
def field_pos(obj, field):
    v = vt(obj)
    if 4 + 2*field >= u16(v): return None
    off = u16(v+4+2*field)
    return obj + off if off else None

def scalar_u32(obj, field, default=0):
    p=field_pos(obj,field); return default if p is None else u32(p)
def scalar_i32(obj, field, default=0):
    p=field_pos(obj,field); return default if p is None else i32(p)
def scalar_u8(obj, field, default=0):
    p=field_pos(obj,field); return default if p is None else u8(p)
def vec_start(fp): return fp + u32(fp)
def table_vec(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=vec_start(fp); n=u32(vs); out=[]
    for i in range(n):
        ep=vs+4+4*i; out.append(ep+u32(ep))
    return out
def int_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=vec_start(fp); n=u32(vs)
    return [i32(vs+4+4*i) for i in range(n)]
def bytes_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return b''
    vs=vec_start(fp); n=u32(vs)
    return b[vs+4:vs+4+n]
def string(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return None
    sp=fp+u32(fp); n=u32(sp)
    return b[sp+4:sp+4+n].decode('utf-8','replace')

def f32s(data): return list(struct.unpack('<'+'f'*(len(data)//4), data))

def get_all():
    r=u32(0); sub=table_vec(r,2)[0]; bufs=table_vec(r,4); tens=table_vec(sub,0)
    infos=[]
    for i,t in enumerate(tens):
        shape=int_vec(t,0); typ=scalar_u8(t,1); buf=scalar_u32(t,2); name=string(t,3)
        data=bytes_vec(bufs[buf],0) if buf < len(bufs) else b''
        vals=np.array(f32s(data), dtype=np.float32) if data else np.array([], dtype=np.float32)
        if data and shape:
            vals=vals.reshape(shape)
        infos.append((i,name,shape,buf,vals))
    ops=table_vec(sub,3)
    return infos, ops

infos, ops=get_all()
for i,name,shape,buf,vals in infos:
    print('\nTENSOR', i, 'shape', shape, 'buf', buf, 'name', name)
    if vals.size:
        print(vals)
print('\nOPS')
for oi,o in enumerate(ops):
    print('op', oi, 'opcode', scalar_u32(o,0), 'inputs', int_vec(o,1), 'outputs', int_vec(o,2), 'builtin_options_type', scalar_u8(o,3), 'custom_options_format', scalar_u8(o,5))
    optp=field_pos(o,4)
    if optp:
        tab=optp+u32(optp)
        fields=[]
        for k in range(8):
            p=field_pos(tab,k)
            if p is None:
                fields.append((k,None,None))
            else:
                fields.append((k,p,scalar_i32(tab,k)))
        print('  options table at', tab, 'vtlen', u16(vt(tab)), 'objlen', u16(vt(tab)+2), 'fields', fields)

arrays={}
for i,name,shape,buf,vals in infos:
    if vals.size: arrays[f't{i}']=vals
np.savez('model_arrays.npz', **arrays)
