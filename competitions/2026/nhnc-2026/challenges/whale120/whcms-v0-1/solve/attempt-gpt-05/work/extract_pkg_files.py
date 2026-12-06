import re,json,sys,os,brotli
from pathlib import Path
exe=Path('work/dist/dist/bin/whcms-web')
b=exe.read_bytes()
pre=b.find(b'(function(process, require, console, EXECPATH_FD', 74000000)
vfs_start=b.find(b'{"0/1/2/3/4"', pre)
# find end of first JSON object by brace matching
s=b[vfs_start:]
level=0; end=None; instr=False; esc=False
for i,c in enumerate(s):
    ch=chr(c)
    if instr:
        if esc: esc=False
        elif ch=='\\': esc=True
        elif ch=='"': instr=False
    else:
        if ch=='"': instr=True
        elif ch=='{': level+=1
        elif ch=='}':
            level-=1
            if level==0:
                end=i+1; break
vfs=json.loads(s[:end])
maxend=0
for entries in vfs.values():
    for k,(off,ln) in entries.items():
        maxend=max(maxend,off+ln)
# Payload starts just before prelude, but there may be 6-byte brotli frame/header? Determine by using maxend plus alignment? Prior pre - maxend = start+? Actually maxend printed.
print('pre',pre,'vfs_start',vfs_start,'vfs entries',len(vfs),'maxend',maxend,'pre-maxend',pre-maxend)
# Try payload_start = pre - maxend, but file entries are brotli frames with maybe compressed lengths. Type 0 length starts at relative off 0, decompress OK from start+6; likely payload_start = pre-maxend and first 6 zeros? Check.
payload_start=pre-maxend
print('payload_start',payload_start,b[payload_start:payload_start+16])
# Decode dict
# after VFS: ,
# default entry then symlinks then dict; easier hardcode dictionary extraction from tail later not needed for file names? Need reverse dict in tail by reading JSON after default.
# We know mapping from earlier tail. Parse args after vfs maybe.
rest=s[end:]
print('after vfs',rest[:100])
# parse next JSON vals by simple decoder using latin1 str because JSON ascii
text=b[vfs_start:].decode('latin1')
dec=json.JSONDecoder()
obj,idx=dec.raw_decode(text)
# skip comma/space
def nextval(i):
    while i<len(text) and text[i] in ' \t\r\n,': i+=1
    val,j=dec.raw_decode(text,i); return val,j
entry,idx=nextval(idx)
symlinks,idx=nextval(idx)
dictmap,idx=nextval(idx)
docomp,idx=nextval(idx)
print('entry',entry,'docomp',docomp,'dict size',len(dictmap))
rev={v:k for k,v in dictmap.items()}
def decode_path(p):
    return '/'.join(rev[x] for x in p.split('/'))
outdir=Path('work/pkg-extract-web'); outdir.mkdir(exist_ok=True)
# Extract server only and route-relevant package source maybe all small? decompress for type 0/1? entries types: 0 maybe bytecode, 1 source content; 2 links; 3 stat.
for codepath, entries in list(vfs.items()):
    path=decode_path(codepath)
    if not (path.startswith('/snapshot/chal/src') or 'express' in path or path.endswith('/package.json')): continue
    safe=path.lstrip('/').replace('/','__')
    for typ,(off,ln) in entries.items():
        raw=b[payload_start+off:payload_start+off+ln]
        # Try brotli at exact and +6 if fails
        outs=[]
        for delta in [0,6,2,4,8,10]:
            try:
                out=brotli.decompress(raw[delta:])
                outs.append((delta,out))
                break
            except Exception: pass
        if outs:
            delta,out=outs[0]
            ext='.brdec'
        else:
            delta=None; out=raw; ext='.raw'
        fn=outdir/(safe+f'.type{typ}{ext}')
        fn.write_bytes(out)
        print(path,'type',typ,'off',off,'len',ln,'delta',delta,'outlen',len(out),'fn',fn)
