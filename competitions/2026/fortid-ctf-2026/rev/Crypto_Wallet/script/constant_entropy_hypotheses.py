#!/usr/bin/env python3
"""Look for deterministic low-entropy *test mnemonic generators* using published APK constants.

No web writeups. All seed entropy candidates below are derived only from
hard-coded app strings, target Ethereum address, AES-GCM nonce/ciphertext,
native airport coordinates, and their simple combinations/hashes.

This cannot crack strong 128-bit random entropy; it only tests whether the
author seeded BIP39 via an accidental deterministic MD5/SHA/Keccak hash.
"""
import hashlib,itertools,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"solver"))
from Crypto.Hash import keccak
from solve import TARGET,DOMAIN,NONCE,CIPHERTEXT,entropy_to_mnemonic,priv_from_mnemonic,eth_address,WORDS
AIR=[(41.99175,-87.889806),(33.941589,-118.40853),(44.884755,-93.222284),(40.641311,-73.778139)]
base=[
    b"Crypto Wallet",b"crypto-wallet",b"Crypto Wallet CTF",b"FortID",
    b"FortID CTF",b"ipaljak",b"Cryptocurrency Wallet",
    b"High-conviction wallets keep recovery proofs close and counterparties closer.",
    b"wallet-recovery",DOMAIN,NONCE,CIPHERTEXT,CIPHERTEXT[:-16],CIPHERTEXT[-16:],
    bytes.fromhex(TARGET),TARGET.encode(),("0x"+TARGET).encode(),
    b"2026",b"2026-10-10",b"m/44'/60'/0'/0/0",b"mnemonic",
    b"ORD LAX MSP JFK",b"ord lax msp jfk",b"ORD,LAX,MSP,JFK",
]
for order in itertools.permutations(AIR):
    for fmt in ('<dd','>dd'):
        base.append(b''.join(struct.pack(fmt,*c) for c in order))
    for place in range(2,9):
        pattern=f"{{:.{place}f}},{{:.{place}f}}"
        coords=[pattern.format(*p) for p in order]
        for sep in (""," ",",","|",":",";","/"):
            base.append(sep.join(coords).encode())
    names=('ORD','LAX','MSP','JFK')
    # gather name permutation corresponding to coordinates
    code=''.join(names[AIR.index(pair)] for pair in order).encode()
    base.extend((code,code.lower(),b",".join(names[AIR.index(pair)].encode() for pair in order)))
generated=[]
for b in base:
    if not b:continue
    for b in (b,b.lower(),b.upper()):
        variants=[b,b+b,b+b+b,b[:16].ljust(16,b'\0')]
        variants.extend((b+DOMAIN,DOMAIN+b,b+NONCE,NONCE+b))
        for v in variants:
            hashes=[v,hashlib.md5(v).digest(),hashlib.sha256(v).digest(),hashlib.sha512(v).digest(),
                   hashlib.sha3_256(v).digest(),hashlib.blake2b(v).digest()]
            ke=keccak.new(digest_bits=256);ke.update(v);hashes.append(ke.digest())
            for h in hashes:
                for candidate in (h[:16],h[-16:],bytes(x^y for x,y in zip(h[:16],h[-16:])) if len(h)>=32 else h[:16]):
                    if len(candidate)==16:generated.append(candidate)
generated=generated[:35000]  # Bound this heuristic to a reproducible finite test.
seen=set()
start=time.monotonic()
checks=0
for entropy in generated:
    if entropy in seen:continue
    seen.add(entropy)
    phrase=" ".join(entropy_to_mnemonic(entropy))
    checks+=1
    if eth_address(priv_from_mnemonic(phrase))==TARGET:
        print("TARGET FOUND!",phrase,"entropy=",entropy.hex(),flush=True)
        from solve import recover
        recover(phrase,True)
        break
else:
    print("No match for",checks,"unique entropy candidates from APK values/hashes, in",round(time.monotonic()-start,2),"seconds",flush=True)
