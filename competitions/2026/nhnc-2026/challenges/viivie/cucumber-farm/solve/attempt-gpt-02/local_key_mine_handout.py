#!/usr/bin/env python3
from __future__ import annotations
import base64, binascii, hashlib, hmac, json, os, pickle, re, zipfile, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
ZIP=Path('/mnt/data/cucumber-farm-handoff.zip')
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
        s.append((m.group(1), bytes.fromhex(m.group(2)), b64.encode(), base64.b64decode(b64)))
assert len(s)==6
first=s[0]
# Build candidate keys
keys=set()
def add_bytes(b:bytes):
    if 1 <= len(b) <= 2048: keys.add(b)
def add_str(x:str):
    if x is None: return
    variants=set()
    x=x.replace('\r\n','\n')
    for y in [x, x.strip(), x.strip('\ufeff'), unicodedata.normalize('NFC',x), unicodedata.normalize('NFKC',x)]:
        if not y: continue
        variants.add(y); variants.add(y.lower()); variants.add(y.upper())
        variants.add(y.replace(' ','')); variants.add(y.replace(' ','_')); variants.add(y.replace(' ','-'))
    for y in variants:
        for enc in ['utf-8','utf-16le','utf-16be']:
            try: add_bytes(y.encode(enc))
            except Exception: pass
# full files, lines, tokens
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    if 'attempt-gpt-05' in str(p): continue
    rel=p.relative_to(ROOT).as_posix(); add_str(rel); add_str(p.name); add_str(p.stem); add_str(p.suffix)
    b=p.read_bytes();
    add_str(str(len(b))); add_str(f'{len(b):x}'); add_str(hashlib.sha256(b).hexdigest()); add_bytes(hashlib.sha256(b).digest())
    add_str(hashlib.md5(b).hexdigest()); add_bytes(hashlib.md5(b).digest())
    add_str(f'{binascii.crc32(b)&0xffffffff:08x}')
    if len(b) <= 70000:
        add_bytes(b)
        txt=b.decode('utf-8',errors='ignore')
        add_str(txt)
        for line in txt.splitlines():
            add_str(line)
            # split after comment markers too
            for part in re.split(r'[=:,;#/*<>\[\]{}()]+', line): add_str(part)
        for m in re.finditer(r'["`\']([^"`\']{1,300})["`\']', txt): add_str(m.group(1))
        for tok in re.findall(r'[\w\-./:+{}@!?%&=]{2,120}', txt, flags=re.UNICODE): add_str(tok)
        # all 2-4 token windows for small tokens in comments/history/catalog
        toks=re.findall(r'[A-Za-z0-9_\-./]{2,40}', txt)
        for n in (2,3,4):
            for i in range(max(0,len(toks)-n+1)):
                if i>5000: break
                chunk=toks[i:i+n]
                for sep in ['', '_', '-', ' ', ':', '|']:
                    add_str(sep.join(chunk))
# zip metadata
if ZIP.exists():
    zb=ZIP.read_bytes(); add_str(hashlib.sha256(zb).hexdigest()); add_bytes(hashlib.sha256(zb).digest()); add_str(str(len(zb)))
    with zipfile.ZipFile(ZIP) as z:
        for info in z.infolist():
            for x in [info.filename, info.CRC, info.file_size, info.compress_size, ''.join(map(str,info.date_time))]: add_str(str(x))
            add_str(f'{info.CRC:08x}')
# theme pair/triple combos from important seeds
important=[]
for x in ['itsneversun','Mutsumi','mutsumi','Wakaba','wakaba','WakabaMutsumi','cucumber','cucumberfarm','cucumber-farm','小黃瓜','若葉睦','若葉睦的小黃瓜農場','WELCOME','Furina','20230817','125290+0000','2026-03-08','2026-01-18','g_lfMG8C9K9pDVAlQOu4HiFtWjVIQp_Z','flag-cucumber','revealFlag','pickle','pickle-lab','cat-keyboard','secret','SECRET_KEY','app.py','/data','/game','/static','WORNING']:
    important.append(x); add_str(x)
for a in important:
    for b in important:
        if a==b: continue
        for sep in ['', '_', '-', ':', '|', '/', '.', ' ']: add_str(a+sep+b)
# transforms on current key set (bounded length)
base=list(keys)
for b in base:
    if len(b)>512: continue
    for alg in [hashlib.md5, hashlib.sha1, hashlib.sha256, hashlib.sha512]:
        d=alg(b).digest(); add_bytes(d); add_str(d.hex())
    # base64 enc/dec
    add_bytes(base64.b64encode(b)); add_bytes(base64.urlsafe_b64encode(b).rstrip(b'='))
    try:
        pad=b'='*((4-len(b)%4)%4)
        dec=base64.urlsafe_b64decode(b+pad)
        add_bytes(dec)
    except Exception: pass
keys={k for k in keys if 1 <= len(k) <= 2048}
print('keys',len(keys))
# Check formulas
def forms(key,msg):
    yield 'hmac_sha256', hmac.new(key,msg,hashlib.sha256).digest()
    yield 'sha256_key_msg', hashlib.sha256(key+msg).digest()
    yield 'sha256_msg_key', hashlib.sha256(msg+key).digest()
    yield 'sha256_key_msg_key', hashlib.sha256(key+msg+key).digest()
    yield 'sha256_msg_key_msg', hashlib.sha256(msg+key+msg).digest()
    yield 'hmac_sha512_first32', hmac.new(key,msg,hashlib.sha512).digest()[:32]
    yield 'hmac_sha512_last32', hmac.new(key,msg,hashlib.sha512).digest()[-32:]
    try: yield 'blake2s_keyed', hashlib.blake2s(msg,key=key[:32]).digest()
    except Exception: pass
    try: yield 'blake2b_keyed32', hashlib.blake2b(msg,key=key[:64],digest_size=32).digest()
    except Exception: pass
views=[('raw',3),('b64',2)]
first_idx,first_dig,first_b64,first_raw=first
checked=0; matches=[]
keys_list=list(keys)
for n,key in enumerate(keys_list,1):
    if n%200000==0: print('progress',n,'checked',checked)
    for viewname,msgidx in views:
        msg=first[msgidx]
        for fname,got in forms(key,msg):
            checked+=1
            if got == first_dig:
                ok=True
                for idx,dig,b64,raw in s[1:]:
                    msg2=raw if viewname=='raw' else b64
                    if dict(forms(key,msg2))[fname] != dig:
                        ok=False; break
                print('MATCH',ok,fname,viewname,repr(key[:200]),'len',len(key))
                matches.append((ok,fname,viewname,key))
print('checked',checked,'matches',len(matches))
