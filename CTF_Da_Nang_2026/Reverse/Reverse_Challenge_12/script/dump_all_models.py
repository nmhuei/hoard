#!/usr/bin/env python3
import struct
from pathlib import Path
import numpy as np

def extract_from_bytes(b):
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

    r=u32(0); sub=table_vec(r,2)[0]; bufs=table_vec(r,4); tens=table_vec(sub,0)
    infos=[]
    for i,t in enumerate(tens):
        shape=int_vec(t,0); typ=scalar_u8(t,1); buf=scalar_u32(t,2); name=string(t,3)
        data=bytes_vec(bufs[buf],0) if buf < len(bufs) else b''
        vals=np.array(f32s(data), dtype=np.float32) if data else np.array([], dtype=np.float32)
        if data and shape:
            vals=vals.reshape(shape)
        infos.append((i,name,shape,buf,vals))
    return infos

models = [
    ("validator_0f33", Path("solver/validator.tflite")),
    ("validator_e035", Path("solver/validator_e035f798.tflite")),
    ("validator_d19f", Path("solver/d19f_0ad372/validator_d19f.tflite")),
]

for label, p in models:
    print("="*60)
    print(label, p)
    infos = extract_from_bytes(p.read_bytes())
    for idx, name, shape, buf, vals in infos:
        if vals.size > 0:
            print(f"Tensor {idx}: {name} shape={shape}")
            if shape == [2]:
                print("  b2:", vals)
            elif shape == [8]:
                print("  b1:", vals)
            elif shape == [8, 16]:
                print("  W1:")
                for r in range(8):
                    nz = np.where(np.abs(vals[r]) > 1e-7)[0]
                    nz_str = ", ".join(f"col {c}: {vals[r, c]:.8f}" for c in nz)
                    print(f"    row {r}: {nz_str}")
            elif shape == [2, 8]:
                print("  W2:")
                print("    row 0 (reject?):", np.round(vals[0], 4))
                print("    row 1 (accept?):", np.round(vals[1], 4))
