#!/usr/bin/env python3
import struct
from pathlib import Path

b = Path('solver/validator.tflite').read_bytes()
print("Total size:", len(b))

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

def table_vec(obj, field):
    fp=field_pos(obj,field)
    if fp is None: return []
    vs=fp + u32(fp); n=u32(vs); out=[]
    for i in range(n):
        ep=vs+4+4*i; out.append(ep+u32(ep))
    return out

def bytes_vec(obj,field):
    fp=field_pos(obj,field)
    if fp is None: return b''
    vs=fp + u32(fp); n=u32(vs)
    return b[vs+4:vs+4+n]

r = u32(0)
bufs = table_vec(r, 4)
print(f"Number of buffers: {len(bufs)}")
for i, buf in enumerate(bufs):
    data = bytes_vec(buf, 0)
    print(f"Buffer {i}: size={len(data)}")
    if len(data) > 0 and len(data) <= 64:
        print("  raw bytes:", data)
        try:
            print("  ascii:", data.decode('ascii'))
        except:
            pass
