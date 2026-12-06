#!/usr/bin/env python3
"""Offline audit of captured-live assets for hidden strings, metadata, appended data, and save samples."""
from __future__ import annotations
import base64, binascii, hashlib, json, os, pickle, re, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HANDOUT = ROOT / 'handout' / 'captured-live'
OUT = ROOT / 'solve' / 'attempt-gpt-05'

FLAG_RE = re.compile(rb'(?:NHNC|grey|flag|FLAG|CTF)\{[^}\r\n]{0,200}\}|(?:NHNC|grey)\{', re.I)
SUSP_RE = re.compile(rb'(flag|secret|key|redeem|code|pickle|hmac|sha256|NHNC|grey|itsneversun|WELCOME)', re.I)

print(f'ROOT={ROOT}')
print('\n[files]')
for p in sorted(HANDOUT.iterdir()):
    b = p.read_bytes()
    print(f'{p.relative_to(ROOT)} size={len(b)} sha256={hashlib.sha256(b).hexdigest()}')

print('\n[string/suspicious scan]')
for p in sorted(HANDOUT.iterdir()):
    b = p.read_bytes()
    matches = [(m.start(), m.group(0)[:80]) for m in SUSP_RE.finditer(b)]
    flags = [(m.start(), m.group(0)[:120]) for m in FLAG_RE.finditer(b)]
    if matches or flags:
        print(f'-- {p.name} --')
        for off, s in flags:
            print('FLAG?', off, s)
        for off, s in matches[:50]:
            print('susp', off, s)
        if len(matches) > 50: print('... total suspicious', len(matches))

print('\n[unicode controls / invisibles in text files]')
for p in sorted(HANDOUT.glob('*')):
    if p.suffix.lower() in {'.js','.css','.html','.txt','.json'}:
        txt = p.read_text('utf-8', errors='replace')
        bad=[]
        for i,ch in enumerate(txt):
            cp=ord(ch)
            if (0x200b <= cp <= 0x200f) or (0x202a <= cp <= 0x202e) or (0x2060 <= cp <= 0x206f) or cp in (0xfeff,):
                bad.append((i, f'U+{cp:04X}'))
        print(p.name, 'controls=', bad[:20], 'count=', len(bad))

print('\n[JPEG structure for Mutsumi.ico]')
img = HANDOUT / 'Mutsumi.ico'
b = img.read_bytes()
# list JPEG markers
pos=0
markers=[]
if b.startswith(b'\xff\xd8'):
    markers.append((0,'SOI',0))
    pos=2
    while pos < len(b):
        if b[pos] != 0xff:
            # entropy coded scan until EOI
            eoi=b.find(b'\xff\xd9', pos)
            if eoi==-1:
                markers.append((pos,'SCAN_DATA_NO_EOI',len(b)-pos)); break
            markers.append((pos,'SCAN_DATA',eoi-pos))
            markers.append((eoi,'EOI',2))
            pos=eoi+2
            if pos < len(b): markers.append((pos,'APPENDED',len(b)-pos))
            break
        # skip fill FFs
        while pos < len(b) and b[pos] == 0xff: pos += 1
        if pos >= len(b): break
        marker = b[pos]; pos += 1
        if marker in [0xd9,0xda] or 0xd0 <= marker <= 0xd7:
            name = {0xd9:'EOI',0xda:'SOS'}.get(marker, f'RST{marker-0xd0}')
            if marker == 0xda:
                if pos+2 > len(b): break
                seglen=int.from_bytes(b[pos:pos+2],'big')
                markers.append((pos-2,name,seglen))
                pos += seglen
                continue
            markers.append((pos-2,name,0))
            continue
        if pos+2 > len(b): break
        seglen=int.from_bytes(b[pos:pos+2],'big')
        name = f'FF{marker:02X}'
        if marker == 0xe0: name='APP0'
        elif marker == 0xed: name='APP13'
        elif marker == 0xdb: name='DQT'
        elif marker == 0xc2: name='SOF2'
        elif marker == 0xc4: name='DHT'
        markers.append((pos-2,name,seglen))
        pos += seglen
for m in markers[:100]: print(m)
print('marker_count', len(markers))

# APP13 printable content
for off,name,seglen in markers:
    if name == 'APP13':
        seg = b[off+4:off+2+seglen]
        print('APP13 printable:', re.sub(rb'[^ -~]+', b' ', seg)[:500])

# Look for appended archives / magic anywhere
magics = {b'PK\x03\x04':'zip', b'7z\xbc\xaf\x27\x1c':'7z', b'\x1f\x8b':'gzip', b'BZh':'bzip2', b'Rar!':'rar', b'\x89PNG':'png', b'GIF8':'gif'}
for magic,name in magics.items():
    locs=[]; start=0
    while True:
        i=b.find(magic,start)
        if i<0: break
        locs.append(i); start=i+1
    if locs: print('magic', name, locs[:20])

# Extract samples from README and decode states
text = (ROOT/'README.md').read_text(errors='replace')
samples = re.findall(r'SAMPLE\s+(\d+):\s+digest=([0-9a-f]{64})\s+\n\s+b64\(pickle\)=([A-Za-z0-9+/=_-]+)', text)
print('\n[signed samples]', len(samples))
for idx,dig,b64 in samples:
    raw=base64.b64decode(b64)
    try:
        obj=pickle.loads(raw)
        print(idx, 'rawlen', len(raw), 'digest', dig[:12], 'keys', list(obj.keys()), 'cucumbers', obj.get('cucumbers'), 'cps?', obj.get('cps'), 'owned', obj.get('owned'), 'active', obj.get('activeEvents'), 'cooldowns', obj.get('eventCooldowns'))
    except Exception as e:
        print(idx, 'decode error', e)
