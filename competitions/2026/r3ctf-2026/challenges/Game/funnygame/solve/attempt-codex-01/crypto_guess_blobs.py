#!/usr/bin/env python3
import hashlib, itertools, string

blob1 = bytes.fromhex("185B843740A46F763203CAA824C4F200F35F84546493142757D3761E28634DCF")
blob2 = bytes.fromhex("24E4EDC3F871CA195EBE5906A0320CF83287F91524234F7D8D51E0436BD0B222")
sufhex = "9A3144F2A18C703DE21BCC8011D792BE4AF0D65A17CEF01362A720B8AF44981D"
suf = bytes.fromhex(sufhex)
texts = [
    b"Approach ring timing rehearsal",
    b"PerfectLedger/LongHashGate/v2",
    b"ChartSignature",
    b"ApproachSalt",
    b"LongHashGate/v2",
    sufhex.encode(),
    suf,
]

def score(bs):
    return sum(b in bytes(string.printable, "ascii") for b in bs)

def show(label, bs):
    if score(bs) >= max(18, len(bs) - 8) or b"R3CTF" in bs or b"{" in bs:
        print(label, repr(bs), bs.hex(), "score", score(bs))

def try_aes():
    try:
        from Crypto.Cipher import AES
    except Exception as e:
        print("no Crypto", e)
        return
    modes = []
    for t in texts:
        for key in [hashlib.md5(t).digest(), hashlib.sha1(t).digest()[:16], hashlib.sha256(t).digest()[:16], hashlib.sha256(t).digest()]:
            for ctname, ct in [("b1", blob1), ("b2", blob2)]:
                for mode in ["ECB", "CBC0"]:
                    try:
                        if mode == "ECB":
                            pt = AES.new(key, AES.MODE_ECB).decrypt(ct)
                        else:
                            pt = AES.new(key[:16], AES.MODE_CBC, bytes(16)).decrypt(ct)
                        show(f"AES-{mode} {ctname} key={t!r} {key.hex()[:16]}", pt)
                    except Exception:
                        pass

def main():
    for t in texts:
        for hname,h in [
            ("md5", hashlib.md5(t).digest()),
            ("sha1", hashlib.sha1(t).digest()),
            ("sha256", hashlib.sha256(t).digest()),
        ]:
            for ctname, ct in [("b1", blob1), ("b2", blob2)]:
                show(f"xor {ctname} {hname} {t!r}", bytes(a^b for a,b in zip(ct, itertools.cycle(h))))
    try_aes()

if __name__ == "__main__":
    main()
