#!/usr/bin/env python3
from __future__ import annotations
import base64, binascii, hashlib, hmac, json, re, zipfile, unicodedata, pickle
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
keys=set()
def addb(b):
    if b and 1 <= len(b) <= 4096: keys.add(bytes(b))
def adds(x):
    if x is None: return
    if not isinstance(x,str): x=str(x)
    vs=set()
    for y in [x, x.strip(), unicodedata.normalize('NFC',x), unicodedata.normalize('NFKC',x)]:
        if y:
            vs.update([y,y.lower(),y.upper(),y.replace(' ',''),y.replace(' ','_'),y.replace(' ','-')])
    for y in vs:
        for enc in ['utf-8','utf-16le','utf-16be']:
            try: addb(y.encode(enc))
            except: pass
# all file metadata/content strings
text_blobs=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    if 'attempt-gpt-05' in str(p): continue
    b=p.read_bytes(); rel=p.relative_to(ROOT).as_posix()
    for x in [rel,p.name,p.stem,p.suffix,len(b),f'{len(b):x}',hashlib.sha256(b).hexdigest(),hashlib.md5(b).hexdigest(),f'{binascii.crc32(b)&0xffffffff:08x}']:
        adds(x)
    addb(hashlib.sha256(b).digest()); addb(hashlib.md5(b).digest())
    if len(b) <= 70000: addb(b)
    if len(b) <= 100000:
        txt=b.decode('utf-8',errors='ignore')
        text_blobs.append(txt)
        adds(txt if len(txt)<4096 else '')
        for line in txt.splitlines():
            if len(line)<=500: adds(line)
        for m in re.finditer(r'["`\']([^"`\']{1,250})["`\']',txt): adds(m.group(1))
        for tok in re.findall(r'[\w\-./:+{}@!?%&=]{3,100}',txt,flags=re.UNICODE): adds(tok)
        for m in re.finditer(r'/\*([\s\S]*?)\*/|<!--([\s\S]*?)-->',txt):
            c=m.group(1) or m.group(2) or ''
            if len(c)<=4096: adds(c)
# json recursive exact strings
try:
    j=json.load(open(ROOT/'handout/captured-live/api_state.json'))
    def walk(o):
        if isinstance(o,dict):
            for k,v in o.items(): adds(k); walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
        else: adds(o)
    walk(j)
except Exception: pass
# zip metadata
if ZIP.exists():
    zb=ZIP.read_bytes(); adds(hashlib.sha256(zb).hexdigest()); addb(hashlib.sha256(zb).digest()); adds(len(zb))
    with zipfile.ZipFile(ZIP) as z:
        for info in z.infolist():
            for x in [info.filename,info.CRC,f'{info.CRC:08x}',info.file_size,info.compress_size,''.join(map(str,info.date_time))]: adds(x)
# important combos
important=['itsneversun','Mutsumi','mutsumi','Wakaba','wakaba','WakabaMutsumi','cucumber','cucumberfarm','cucumber-farm','cucumber farm','小黃瓜','若葉睦','若葉睦的小黃瓜農場','WELCOME','Furina','20230817','125290+0000','2026-03-08','2026-01-18','g_lfMG8C9K9pDVAlQOu4HiFtWjVIQp_Z','flag-cucumber','revealFlag','pickle','pickle-lab','cat-keyboard','secret','SECRET_KEY','app.py','data','game','static','WORNING','warning']
for x in important: adds(x)
for a in important:
  for b in important:
    if a==b: continue
    for sep in ['', '_', '-', ':', '|', '/', '.', ' ']: adds(a+sep+b)
# transforms on copy, bounded
base=list(keys)
for b in base:
    if len(b) <= 512:
        for alg in [hashlib.md5,hashlib.sha1,hashlib.sha256,hashlib.sha512]:
            d=alg(b).digest(); addb(d); adds(d.hex())
        addb(base64.b64encode(b)); addb(base64.urlsafe_b64encode(b).rstrip(b'='))
        try:
            addb(base64.urlsafe_b64decode(b+b'='*((4-len(b)%4)%4)))
        except Exception: pass
print('keys',len(keys),flush=True)
# formulas
def calc(fname,key,msg):
    if fname==0: return hmac.new(key,msg,hashlib.sha256).digest()
    if fname==1: return hashlib.sha256(key+msg).digest()
    if fname==2: return hashlib.sha256(msg+key).digest()
    if fname==3: return hashlib.sha256(key+msg+key).digest()
    if fname==4: return hmac.new(key,msg,hashlib.sha512).digest()[:32]
    if fname==5: return hmac.new(key,msg,hashlib.sha512).digest()[-32:]
    if fname==6:
        try: return hashlib.blake2s(msg,key=key[:32]).digest()
        except: return None
    if fname==7:
        try: return hashlib.blake2b(msg,key=key[:64],digest_size=32).digest()
        except: return None
names=['hmac_sha256','sha256_key_msg','sha256_msg_key','sha256_key_msg_key','hmac_sha512_first32','hmac_sha512_last32','blake2s_keyed','blake2b_keyed32']
first=s[0]
checked=0; matches=[]
for n,key in enumerate(list(keys),1):
    if n%200000==0: print('progress',n,flush=True)
    for view,msg in [('raw',first[3]),('b64',first[2])]:
        for fi in range(8):
            got=calc(fi,key,msg); checked+=1
            if got==first[1]:
                ok=True
                for idx,dig,b64,raw in s[1:]:
                    if calc(fi,key, raw if view=='raw' else b64) != dig:
                        ok=False; break
                print('MATCH',ok,names[fi],view,repr(key[:200]),len(key),flush=True)
                matches.append((ok,names[fi],view,key))
print('checked',checked,'matches',len(matches),flush=True)
