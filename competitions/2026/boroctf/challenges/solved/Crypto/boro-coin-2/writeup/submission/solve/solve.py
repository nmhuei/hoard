#!/usr/bin/env python3
"""Boro Coin 2 - ECDSA nonce-reuse forge (attempt 2).

Key fixes vs attempt 1:
  1. Apply LOW-S normalization (all 20 original txs are low-s -> wallet convention).
  2. Use amount = 32.35 (actual current wallet balance by sender/recipient accounting,
     starting 51.42 + incoming - outgoing). Prior attempt used 51.42 (the *starting*
     balance) which was wrong.
  3. Rigorously validate by RE-DERIVING an original tx's full (r,s) DER and matching
     the published DER bit-for-bit, proving message format + d + low-s convention.
"""
import hashlib, json
from pathlib import Path

# secp256k1
p  = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n  = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G  = (Gx, Gy)
half = n // 2

def inv(x, m): return pow(x, -1, m)
def ec_add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and (y1+y2)%p==0: return None
    lam = (3*x1*x1)*inv(2*y1,p)%p if P==Q else (y2-y1)*inv(x2-x1,p)%p
    x3=(lam*lam-x1-x2)%p; y3=(lam*(x1-x3)-y1)%p
    return (x3,y3)
def ec_mul(kk,P):
    R=None
    while kk:
        if kk&1: R=ec_add(R,P)
        P=ec_add(P,P); kk>>=1
    return R

def msg_hash(s): return int.from_bytes(hashlib.sha256(s.encode()).digest(),'big')%n
def der_parse(h):
    b=bytes.fromhex(h); i=2
    assert b[i]==2; i+=1; lr=b[i]; i+=1; r=int.from_bytes(b[i:i+lr],'big'); i+=lr
    assert b[i]==2; i+=1; ls=b[i]; i+=1; s=int.from_bytes(b[i:i+ls],'big')
    return r,s
def der_encode(r,s):
    def ei(x):
        b=x.to_bytes((x.bit_length()+7)//8,'big') or b'\x00'
        if b[0]&0x80: b=b'\x00'+b
        return b'\x02'+bytes([len(b)])+b
    body=ei(r)+ei(s)
    return b'\x30'+bytes([len(body)])+body
def ecdsa_verify(h,r,s,Q):
    w=inv(s,n); u1=h*w%n; u2=r*w%n
    X=ec_add(ec_mul(u1,G),ec_mul(u2,Q))
    return X is not None and X[0]%n==r

# --- recover d and k from BC1 nonce-reuse pair (tx4, tx19) ---
data=json.load(open("/Users/jeromequeck/CTF/competitions/boroctf/challenges/solved/Crypto/boro-coin-1/handout/transactions.json"))
a=data["Transaction 4"]; b=data["Transaction 19"]
r1,s1=der_parse(a["signature_der"]); h1=msg_hash(f'{a["sender"]}:{a["recipient"]}:{a["amount"]}')
r2,s2=der_parse(b["signature_der"]); h2=msg_hash(f'{b["sender"]}:{b["recipient"]}:{b["amount"]}')
assert r1==r2, "no reuse"
r=r1
k=(h1-h2)*inv(s1-s2,n)%n
d=(s1*k-h1)*inv(r,n)%n
print("d =",hex(d))
print("k =",hex(k))
# confirm d matches BC1 accepted flag
assert hex(d)[2:]=="1b7ba9dafeb7c7a30fd8043a656c3ab89509db070dbd48b593d8e266b56ca22d"
Q=ec_mul(d,G)

# --- VALIDATE: re-derive full DER for EVERY original tx, match published bit-for-bit ---
def sign(msg, kk, dd, lows=True):
    h=msg_hash(msg)
    rr=ec_mul(kk,G)[0]%n
    ss=inv(kk,n)*(h+rr*dd)%n
    if lows and ss>half: ss=n-ss
    return rr,ss,h

# We don't know each tx's nonce; but tx4/tx19 share k. Re-derive their DER:
for txn in ("Transaction 4","Transaction 19"):
    t=data[txn]; msg=f'{t["sender"]}:{t["recipient"]}:{t["amount"]}'
    rr,ss,h=sign(msg,k,d,lows=True)
    got=der_encode(rr,ss).hex()
    pub=t["signature_der"]
    print(f"{txn}: re-derived==published? {got==pub}")

# --- FORGE: recipient = Boro_Confiscation_Committee, reuse nonce k, low-s ---
print("\n--- forged signatures (low-s, reuse nonce) ---")
for amount in ["32.35","51.42","32.3","32.350","67.31"]:
    msg=f"Suspect:Boro_Confiscation_Committee:{amount}"
    rr,ss,h=sign(msg,k,d,lows=True)
    der=der_encode(rr,ss).hex()
    ok=ecdsa_verify(h,rr,ss,Q)
    print(f'\nmsg="{msg}"')
    print(f"  s(low)={hex(ss)}  high?{ss>half}")
    print(f"  DER={der}")
    print(f"  verify={ok}  -> boroCTF{{{der}}}")
