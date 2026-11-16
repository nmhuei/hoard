#!/usr/bin/env python3
import struct
from pathlib import Path

b = Path('solver/validator.tflite').read_bytes()

def u8(p): return b[p]
def u16(p): return struct.unpack_from('<H', b, p)[0]
def u32(p): return struct.unpack_from('<I', b, p)[0]
def i32(p): return struct.unpack_from('<i', b, p)[0]
def f32(p): return struct.unpack_from('<f', b, p)[0]

def vt(obj): return obj - i32(obj)
def field_pos(obj, field):
    v = vt(obj)
    if 4 + 2*field >= u16(v): return None
    off = u16(v+4+2*field)
    return obj + off if off else None

def table_vec(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=fp + u32(fp); n=u32(vs); out=[]
    for i in range(n):
        ep=vs+4+4*i; out.append(ep+u32(ep))
    return out

def int_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=fp + u32(fp); n=u32(vs)
    return [i32(vs+4+4*i) for i in range(n)]

def float_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=fp + u32(fp); n=u32(vs)
    return [f32(vs+4+4*i) for i in range(n)]

def string(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return None
    sp=fp+u32(fp); n=u32(sp)
    return b[sp+4:sp+4+n].decode('utf-8','replace')

r=u32(0); sub=table_vec(r,2)[0]; tens=table_vec(sub,0)
for i, t in enumerate(tens):
    name = string(t, 3)
    # field 4 is quantization table in Tensor schema
    q_pos = field_pos(t, 4)
    print(f"Tensor {i}: {name}")
    if q_pos:
        q_tab = q_pos + u32(q_pos)
        # QuantizationParameters fields:
        # 0: min (vec float)
        # 1: max (vec float)
        # 2: scale (vec float)
        # 3: zero_point (vec int64)
        # 4: details (QuantizationDetails)
        # 5: quantized_dimension (int)
        min_v = float_vec(q_tab, 0)
        max_v = float_vec(q_tab, 1)
        scale_v = float_vec(q_tab, 2)
        print(f"  Quantization: min={min_v}, max={max_v}, scale={scale_v}")
    else:
        print("  No quantization table")
