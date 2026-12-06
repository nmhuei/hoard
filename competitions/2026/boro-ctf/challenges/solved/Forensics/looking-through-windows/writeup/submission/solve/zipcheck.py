import struct, zlib, sys

# ZipCrypto key-schedule implementation for validation / small-wordlist tests.
# For rockyou-scale cracking use rockyou_run.py (same algorithm, optimised loop).
#
# Usage: python3 zipcheck.py <password>
#   -> prints decrypted plaintext and CRC match result.
#
# Hardcoded to the flag.zip recovered from this challenge:
#   ciphertext = 41 bytes (12-byte ZipCrypto header + 29-byte Store payload)
#   expected CRC32 = 0xfa2b3a69

table=[0]*256
for i in range(256):
    c=i
    for _ in range(8):
        c=(0xEDB88320 ^ (c>>1)) if (c&1) else (c>>1)
    table[i]=c
def crc32b(crc,b):
    return (crc>>8) ^ table[(crc^b)&0xff]

class ZC:
    def __init__(self,pw):
        self.k0=0x12345678; self.k1=0x23456789; self.k2=0x34567890
        for ch in pw: self.up(ch)
    def up(self,b):
        self.k0=crc32b(self.k0,b)
        self.k1=(self.k1+(self.k0&0xff))&0xffffffff
        self.k1=(self.k1*134775813+1)&0xffffffff
        self.k2=crc32b(self.k2,(self.k1>>24)&0xff)
    def dec_byte(self,c):
        t=(self.k2|2)&0xffff
        k=((t*(t^1))>>8)&0xff
        p=c^k
        self.up(p)
        return p

# ciphertext = 41 bytes (12 header + 29 data)
ct=bytes.fromhex("2b7fa2b2d3b8839f7e9d3cbeaad1c175919e061fc94d85566589ba8e8ddf7c6643ba17195558d7eaff")
EXPECT_CRC=0xfa2b3a69

def trypw(pw):
    z=ZC(pw.encode() if isinstance(pw,str) else pw)
    dec=bytes(z.dec_byte(c) for c in ct)
    data=dec[12:]
    ok=(zlib.crc32(data)&0xffffffff)==EXPECT_CRC
    return data, ok

if __name__=="__main__":
    if len(sys.argv) < 2:
        print("usage: zipcheck.py <password>")
        sys.exit(1)
    pw = sys.argv[1]
    data, ok = trypw(pw)
    print(f"password: {pw!r}")
    print(f"CRC match: {ok}")
    print(f"plaintext: {data!r}")
