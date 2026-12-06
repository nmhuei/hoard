#!/usr/bin/env python3
import hashlib, itertools, string
from Crypto.Cipher import AES

hexes = [
"185B843740A46F763203CAA824C4F200F35F84546493142757D3761E28634DCF",
"24E4EDC3F871CA195EBE5906A0320CF83287F91524234F7D8D51E0436BD0B222",
"2B435F2B9A9988644E238217223E5A37840E891F5BE717B5F473CC994B431287",
"57D64C9382E70E3EDB972719E4F0E4975764B8B00B18708D953947D79B2F15CF",
"7625328C89E295E3886BEBBE07610B9844549E9426B89E88363D6181238BE7BD",
"B96011119ACC5F7C81E7008046A9DBFB1963525A87B789C636F9F650B9440AAE",
]
blobs = [bytes.fromhex(x) for x in hexes]
labels = [f"h{i}" for i in range(len(blobs))]
words = [
    b"Approach ring timing rehearsal", b"PerfectLedger/LongHashGate/v2",
    b"CachedResultBlob", b"ExpectedAccuracyCrc", b"ChartSignature", b"ApproachSalt",
    b"R3CTF", b"FunnyGame",
]

def score(bs):
    return sum(b in bytes(string.printable, "ascii") for b in bs)
def interesting(bs):
    return b"R3CTF" in bs or b"{" in bs or (score(bs) >= 26 and any(65 <= b <= 122 for b in bs))
def show(label, bs):
    if interesting(bs):
        print(label, repr(bs), bs.hex(), score(bs))
def xor(a,b):
    return bytes(x^y for x,y in zip(a,itertools.cycle(b)))

def main():
    for i,a in enumerate(blobs):
        for j,b in enumerate(blobs):
            if i < j:
                show(f"xor h{i} h{j}", xor(a,b))
    allcat = b"".join(blobs)
    for i,ct in enumerate(blobs):
        for w in words + blobs:
            keys = [w, hashlib.md5(w).digest(), hashlib.sha1(w).digest()[:16], hashlib.sha256(w).digest()[:16], hashlib.sha256(w).digest()]
            for key in keys:
                show(f"xor h{i} key {key.hex()[:12]}", xor(ct,key))
                if len(key) in (16,24,32):
                    for mode in ("ECB","CBC0"):
                        try:
                            cipher = AES.new(key, AES.MODE_ECB) if mode=="ECB" else AES.new(key[:16], AES.MODE_CBC, bytes(16))
                            show(f"AES-{mode} h{i} key {key.hex()[:12]}", cipher.decrypt(ct))
                        except Exception:
                            pass
    for klen in range(1,17):
        key = allcat[:klen]
        show(f"xor all first{klen}", xor(allcat, key))

if __name__ == "__main__":
    main()
