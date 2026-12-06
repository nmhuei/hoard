"""JUMBF / APP11 / JPEG container constructor for dbench_jumbf.

Container layout (per db_extract_jumbfs_from_jpg1):
  JPEG: FF D8 (SOI) | <APP11 markers...> | FF DA (SOS, terminates extract loop)
  APP11 marker: FF EB | len(2) | CI='JP'(2) | En(2) | Z(4) | <JUMBF box bytes for this marker>
    len = 10 + (jumbf bytes in this marker)   [len includes its own 2 bytes]
  JUMBF superbox: Lbox(4) Tbox='jumb'(4) [XL(8) if Lbox==1] | jumd desc box | content boxes | [free box]
  jumd desc box: Lbox(4) Tbox='jumd'(4) | uuid(16) | toggles(1) | [label\\0] [id(4)] [hash(32)] [privbox]
  generic box:   Lbox(4) Tbox(4) [XL(8)] | payload
"""
import struct

def u16(x): return struct.pack(">H", x & 0xFFFF)
def u32(x): return struct.pack(">I", x & 0xFFFFFFFF)
def u64(x): return struct.pack(">Q", x & 0xFFFFFFFFFFFFFFFF)

# JUMBF content-type UUIDs (16 bytes) from dbench_jumbf.h
UUID_JSON = bytes([0x6A,0x73,0x6F,0x6E,0x00,0x11,0x00,0x10,0x80,0x00,0x00,0xAA,0x00,0x38,0x9B,0x71])
UUID_XML  = bytes([0x78,0x6D,0x6C,0x20,0x00,0x11,0x00,0x10,0x80,0x00,0x00,0xAA,0x00,0x38,0x9B,0x71])
UUID_UUID = bytes([0x75,0x75,0x69,0x64,0x00,0x11,0x00,0x10,0x80,0x00,0x00,0xAA,0x00,0x38,0x9B,0x71])
UUID_EMB  = bytes([0x40,0xCB,0x0C,0x32,0xBB,0x8A,0x48,0x9D,0xA7,0x0B,0x2A,0xD6,0xF4,0x7F,0x43,0x69])
UUID_CBOR = bytes([0x63,0x62,0x6F,0x72,0x00,0x11,0x00,0x10,0x80,0x00,0x00,0xAA,0x00,0x38,0x9B,0x71])

T_JUMB = 0x6a756d62
T_JUMD = 0x6a756d64
T_JSON = 0x6a736f6e
T_XML  = 0x786d6c20
T_UUID = 0x75756964
T_BFDB = 0x62666462
T_FREE = 0x66726565
T_PRIV = 0x70726976

def box(tbox, payload=b"", lbox=None, xl=None):
    """Generic box. lbox override lets us forge a wrong length. xl forces XL form."""
    if xl is not None:
        body = u32(1) + u32(tbox) + u64(xl) + payload
        return body
    if lbox is None:
        lbox = 8 + len(payload)
    return u32(lbox) + u32(tbox) + payload

def jumd(uuid16, toggles, label=None, idval=None, hash32=None, privbox=None, lbox=None):
    p = bytes(uuid16) + bytes([toggles & 0xFF])
    if label is not None:
        p += label + b"\x00"
    if idval is not None:
        p += u32(idval)
    if hash32 is not None:
        p += hash32
    if privbox is not None:
        p += privbox
    if lbox is None:
        lbox = 8 + len(p)
    return u32(lbox) + u32(T_JUMD) + p

# toggle bits for jumd: bit1=requestable(0x01) bit2=label(0x02) bit3=id(0x04) bit4=hash(0x08) bit5=priv(0x10)

def jumb_super(desc_box, content=b"", lbox=None, xl=None):
    payload = desc_box + content
    if xl is not None:
        return u32(1) + u32(T_JUMB) + u64(xl) + payload
    if lbox is None:
        lbox = 8 + len(payload)
    return u32(lbox) + u32(T_JUMB) + payload

def app11(jumbf_bytes, en=1, z=1, marker_len=None):
    """One APP11 marker carrying jumbf_bytes. marker_len overrides len field (=> overflow)."""
    ci = b"JP"
    body = ci + u16(en) + u32(z) + jumbf_bytes
    if marker_len is None:
        marker_len = 2 + len(body)   # +2 for the len field itself
    return b"\xFF\xEB" + u16(marker_len) + body

def jpeg(*markers, tail=b"\xFF\xDA"):
    return b"\xFF\xD8" + b"".join(markers) + tail

if __name__ == "__main__":
    # sanity: a clean JUMBF (UUID content type, label 'c2pa', one inner content box)
    desc = jumd(UUID_UUID, toggles=0x03, label=b"c2pa")
    inner = box(T_JSON, b'{"hello":1}')
    sup = jumb_super(desc, inner)
    j = jpeg(app11(sup))
    import sys
    sys.stdout.buffer.write(j)
