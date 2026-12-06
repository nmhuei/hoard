#!/usr/bin/env python3
from __future__ import annotations
import base64, binascii, hashlib, hmac, json, os, pickle, re, struct, itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'solve'/'attempt-gpt-05'
# samples
lines=(ROOT/'README.md').read_text(encoding='utf-8', errors='replace').splitlines()
s=[]
for i,line in enumerate(lines):
    m=re.search(r'SAMPLE\s+(\d+):\s*digest=([0-9a-f]{64})', line)
    if m:
        b64=''
        for j in range(i+1,min(i+5,len(lines))):
            m2=re.search(r'b64\(pickle\)=([A-Za-z0-9+/=_-]+)', lines[j])
            if m2: b64=m2.group(1); break
        raw=base64.b64decode(b64)
        obj=pickle.loads(raw)
        s.append((m.group(1), bytes.fromhex(m.group(2)), b64.encode(), raw, obj))
assert len(s)==6
# candidate material from handout and top-level files
cands=set()
def add(x):
    if x is None: return
    if isinstance(x,str):
        vals=[x, x.strip()]
        for v in vals:
            if v:
                cands.add(v.encode())
                cands.add(v.lower().encode())
                cands.add(v.upper().encode())
                try:
                    cands.add(v.encode('utf-16le'))
                    cands.add(v.encode('utf-16be'))
                except Exception: pass
    elif isinstance(x,bytes):
        if x: cands.add(x)
# direct strings
seed_strings='''
itsneversun
Mutsumi
Wakaba Mutsumi Farm
WakabaMutsumiFarm
若葉睦的小黃瓜農場
若葉睦
小黃瓜
cucumber
cucumber farm
cucumber-farm
mutsumiFarmSettings
Mutsumi Farm
Mutsumi.ico
game.js
styles.css
api_state.json
app.py
/game
/static
/data
WELCOME
Furina
20230817
125290+0000
2025-11-08
2025-12-02
2026-01-05
2026-01-15
2026-01-18
2026-02-07
2026-02-19
2026-03-08
2026-03-24
g_lfMG8C9K9pDVAlQOu4HiFtWjVIQp_Z
flag-cucumber
revealFlag
pickle-lab
cat-keyboard
secret-cucumber
golden-cucumber
金色小黃瓜
'''.strip().splitlines()
for x in seed_strings: add(x)
# JSON recursive strings and numbers
j=json.load(open(ROOT/'handout/captured-live/api_state.json'))
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items(): add(k); walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
    elif isinstance(o,(str,int,float,bool)):
        add(str(o))
walk(j)
# text tokens and quoted strings from handout
for p in (ROOT/'handout'/'captured-live').iterdir():
    b=p.read_bytes(); add(p.name); add(p.as_posix()); add(hashlib.sha256(b).hexdigest()); add(hashlib.md5(b).hexdigest())
    if p.suffix.lower() in {'.js','.css','.html','.txt','.json'}:
        txt=b.decode('utf-8',errors='ignore')
        for tok in re.findall(r'[A-Za-z0-9_\-./]{3,80}',txt): add(tok)
        for q in re.findall(r'["`\']([^"`\']{1,100})["`\']',txt): add(q)
# ICO metadata printable chunks
b=(ROOT/'handout/captured-live/Mutsumi.ico').read_bytes()
for tok in re.findall(rb'[ -~]{4,80}',b): add(tok)
# Transform candidates: common affixes, hashes, base64/url decode action token
base=list(cands)
for x in base:
    for pref,suf in [(b'',b''),(b'secret',b''),(b'',b'secret'),(b'SECRET_KEY=',b''),(b'key=',b''),(b'salt',b''),(b'',b'salt'),(b'cucumber',b''),(b'',b'cucumber'),(b'Mutsumi',b''),(b'',b'Mutsumi')]:
        cands.add(pref+x+suf)
    for alg in [hashlib.md5,hashlib.sha1,hashlib.sha256,hashlib.sha512]:
        h=alg(x).hexdigest().encode(); cands.add(h); cands.add(bytes.fromhex(h.decode()))
    # urlsafe b64 decode if plausible
    try:
        pad=b'='*((4-len(x)%4)%4)
        dec=base64.urlsafe_b64decode(x+pad)
        if dec and all(0<=c<256 for c in dec): cands.add(dec)
    except Exception: pass
cands={c for c in cands if 1 <= len(c) <= 256}
print('candidate count',len(cands))
# message views
views=[]
for idx,dig,b64,raw,obj in s:
    js=json.dumps(obj, sort_keys=True, separators=(',',':')).encode()
    views.append((idx,dig,{
        'raw': raw,
        'b64': b64,
        'hexraw': raw.hex().encode(),
        'repr': repr(obj).encode(),
        'json': js,
        'str': str(obj).encode(),
    }))
# unkeyed formulas all samples
unkeyed=[]
for name in ['raw','b64','hexraw','repr','json','str']:
    for algname,alg in [('sha256',hashlib.sha256),('sha3_256',hashlib.sha3_256),('blake2s',hashlib.blake2s),('blake2b32',lambda d: hashlib.blake2b(d,digest_size=32))]:
        ok=True
        for idx,dig,vd in views:
            if alg(vd[name]).digest()!=dig: ok=False; break
        if ok: unkeyed.append((algname,name))
print('unkeyed matches',unkeyed)
# first-sample filter then verify all
forms=[]
def digest_forms(key,msg):
    yield 'hmac_sha256', hmac.new(key,msg,hashlib.sha256).digest()
    yield 'sha256_key_msg', hashlib.sha256(key+msg).digest()
    yield 'sha256_msg_key', hashlib.sha256(msg+key).digest()
    yield 'sha256_key_msg_key', hashlib.sha256(key+msg+key).digest()
    yield 'hmac_sha512_first32', hmac.new(key,msg,hashlib.sha512).digest()[:32]
    yield 'hmac_sha512_last32', hmac.new(key,msg,hashlib.sha512).digest()[-32:]
    yield 'hmac_sha3_256', hmac.new(key,msg,hashlib.sha3_256).digest()
    try: yield 'blake2s_keyed', hashlib.blake2s(msg,key=key[:32]).digest()
    except Exception: pass
    try: yield 'blake2b_keyed32', hashlib.blake2b(msg,digest_size=32,key=key[:64]).digest()
    except Exception: pass
first_idx,first_dig,first_views=views[0]
checked=0
matches=[]
for key in cands:
    for viewname,msg in first_views.items():
        for form,got in digest_forms(key,msg):
            checked+=1
            if got==first_dig:
                ok=True
                for idx,dig,vd in views[1:]:
                    if dict(digest_forms(key,vd[viewname])).get(form)!=dig:
                        ok=False; break
                matches.append((ok,form,viewname,key))
                print('candidate first match all?',ok,form,viewname,key[:120])
print('checked first-sample formulas', checked, 'matches', len(matches))
# Special: combine two small keys/tokens as key or salt for action token and its b64-decode
print('done')
