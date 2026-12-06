import zlib,sys
table=[0]*256
for i in range(256):
    c=i
    for _ in range(8): c=(0xEDB88320^(c>>1)) if (c&1) else (c>>1)
    table[i]=c
def cb(crc,b): return (crc>>8)^table[(crc^b)&0xff]
ct=bytes.fromhex("2b7fa2b2d3b8839f7e9d3cbeaad1c175919e061fc94d85566589ba8e8ddf7c6643ba17195558d7eaff")
EXPECT=0xfa2b3a69
CHECKHI=(EXPECT>>24)&0xff  # 0xfa  -- last header byte should decrypt to this
def run(pw):
    k0=0x12345678;k1=0x23456789;k2=0x34567890
    for b in pw:
        k0=cb(k0,b); k1=(k1+(k0&0xff))&0xffffffff; k1=(k1*134775813+1)&0xffffffff; k2=cb(k2,(k1>>24)&0xff)
    out=bytearray()
    for i,c in enumerate(ct):
        t=(k2|2)&0xffff; ks=((t*(t^1))>>8)&0xff; p=c^ks
        k0=cb(k0,p); k1=(k1+(k0&0xff))&0xffffffff; k1=(k1*134775813+1)&0xffffffff; k2=cb(k2,(k1>>24)&0xff)
        out.append(p)
        if i==11 and out[11]!=CHECKHI: return None  # prefilter
    data=bytes(out[12:])
    if (zlib.crc32(data)&0xffffffff)==EXPECT: return data
    return None
import sys
cnt=0
for line in open(sys.argv[1],'rb'):
    pw=line.rstrip(b'\r\n')
    cnt+=1
    r=run(pw)
    if r is not None:
        print("FOUND:",pw,"->",r); sys.exit(0)
print("exhausted",cnt,"no match")
