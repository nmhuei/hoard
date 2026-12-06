#!/usr/bin/env python3
"""Scan allocator families missed/mislabeled by previous kmalloc-96 triage.

Earlier scripts heavily covered __kmalloc_cache_noprof(size in w2) and
sock_kmalloc/copy wrappers.  One later wrapper scan accidentally labeled raw
0xf6004 as __kmalloc_noprof; in this Image, __kmalloc_noprof is raw 0xf5df0,
and 0xf6004 is __kmalloc_node_track_caller_noprof.  This pass audits those
size-in-x0 families for kmalloc-96-sized requests and follows the returned
pointer around +0x40/+0x48.
"""
from __future__ import annotations
import bisect, pathlib, re, struct, subprocess
from typing import Optional

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE / 'work'
IMG = ROOT / 'handout/pwn_mte/artifacts/Image'
BASE = 0xffff800080000000
KSYMTAB_LO, KSYMTAB_HI = 0x45D000, 0x490000
TARGETS = {
    0x0f5df0: ('__kmalloc_noprof', 'x0'),
    0x0f5be4: ('__kmalloc_node_noprof', 'x0'),
    0x0f6004: ('__kmalloc_node_track_caller_noprof', 'x0'),
    0x0f5bc8: ('__kmalloc_large_node_noprof', 'x0'),
    0x0f5af4: ('__kmalloc_large_noprof', 'x0'),
    0x0c228c: ('kmemdup_array', 'x1'),
    0x0c2d80: ('kvrealloc_noprof', 'x2'),
    0x0c2358: ('__kvmalloc_node_noprof', 'x0'),
}
BUCKET_LO, BUCKET_HI = 0x41, 0x60
WATCH_LO, WATCH_HI = 0x38, 0x60
FIELD_LO, FIELD_HI = 0x40, 0x48
TAIL_LO, TAIL_HI = 0x48, 0x60
REGSZ={'x':8,'w':4,'q':16,'d':8,'s':4,'h':2,'b':1}

def ensure_dis() -> pathlib.Path:
    WORK.mkdir(exist_ok=True)
    # Reuse the existing large raw-Image disassembly when present to avoid
    # bloating this attempt with another 78 MB generated file.
    cached = ROOT / 'solve/attempt-gpt-20/work/Image.dis'
    if cached.exists():
        return cached
    raw = WORK / 'Image.raw'; elf = WORK / 'Image.elf'; dis = WORK / 'Image.dis'
    if not raw.exists(): raw.write_bytes(IMG.read_bytes())
    if not elf.exists():
        subprocess.run(['llvm-objcopy','-I','binary','-O','elf64-littleaarch64','-B','aarch64',
            '--rename-section','.data=.text,alloc,load,code,readonly,data,contents',str(raw),str(elf)], check=True)
    if not dis.exists():
        with dis.open('w') as fp:
            subprocess.run(['llvm-objdump','-D','--triple=aarch64',str(elf)], check=True, stdout=fp)
    return dis

def instr(line: str) -> str:
    s=line.split(':',1)[1].strip() if ':' in line else line.strip()
    parts=s.split('\t')
    if len(parts)>=2 and re.fullmatch(r'[0-9a-f]{8}\s*', parts[0].strip()):
        s=' '.join(p.strip() for p in parts[1:] if p.strip())
    return s

def parse_addr(line: str) -> Optional[int]:
    m=re.match(r'\s*(?:ffff800080)?([0-9a-f]{6,}):', line)
    if not m: return None
    a=int(m.group(1),16)
    return a-BASE if a>=BASE else a

def call_target(t: str) -> Optional[int]:
    m=re.search(r'\bbl\s+0x(?:ffff800080)?([0-9a-f]+)', t)
    if not m: return None
    a=int(m.group(1),16)
    return a-BASE if a>=BASE else a

def exports():
    img=IMG.read_bytes(); out=[]
    for off in range(KSYMTAB_LO, min(KSYMTAB_HI,len(img)-12),12):
        vr,nr,ns=struct.unpack_from('<iii', img, off)
        val=off+vr; no=off+4+nr
        if 0<=val<len(img) and 0<=no<len(img):
            end=img.find(b'\0', no, min(no+180,len(img)))
            if end!=-1:
                b=img[no:end]
                if b and all(32<=c<127 for c in b):
                    out.append((val,b.decode(errors='replace')))
    return sorted(set(out))

def nearest(exps, addr:int)->str:
    vals=[a for a,_ in exps]
    i=bisect.bisect_right(vals, addr)-1
    if i<0: return 'pre-symbol'
    a,n=exps[i]
    return f'{n}+0x{addr-a:x}'

def reg_alias(reg: str) -> str:
    return 'x'+reg[1:] if reg.startswith('w') else reg

def size_clues_before(lines, idx, sizereg='x0', window=48):
    # Lightweight backwards recognizer for x0/x1/x2 length setup.  It reports
    # constants, arithmetic, and comparisons without pretending full CFG knowledge.
    regs={}
    clues=[]
    sr=reg_alias(sizereg)
    for j in range(idx-1, max(-1,idx-window)-1, -1):
        t=instr(lines[j]); a=parse_addr(lines[j])
        # direct mov immediate into size reg
        m=re.match(rf'mov\s+([wx]{sr[1:]}),\s*#(0x[0-9a-f]+|\d+)', t)
        if m:
            return int(m.group(2),0), f'`{t}` @ `0x{a:x}`'
        if re.search(rf'\b(cmp|subs?|adds?|and|orr|ubfx|lsl|lsr|add|sub|csel|csinc)\s+[wx]{sr[1:]}\b', t) or re.search(rf'\b[wx]{sr[1:]}\b', t):
            if any(op in t for op in ['cmp','add','sub','and','orr','ubfx','lsl','lsr','csel','csinc','mov']):
                clues.append(f'`{t}` @ `0x{a:x}`')
        if re.search(r'\bbl\s+0x', t):
            break
    return None, ' ; '.join(reversed(clues[-5:])) if clues else 'var/unknown'

def reg_size(r: str)->int: return REGSZ.get(r[0],8)

def mem_access(t: str):
    m=re.match(r'\s*(ldr|ldur|ldrb|ldrh|ldrsb|ldrsh|ldrsw|ldp|ldpsw|str|stur|strb|strh|stp|stlr|stlrb|stlrh)\s+(.+)',t)
    if not m: return None
    op, rest=m.groups(); kind='load' if op.startswith('ld') else 'store'
    bm=re.search(r'\[(x\d+|sp)(?:,\s*#?(-?0x[0-9a-f]+|-?\d+))?\]', rest)
    if not bm: return None
    base=bm.group(1); off=int(bm.group(2),0) if bm.group(2) else 0
    regs=re.findall(r'\b([xwqdsbh]\d+|xzr|wzr)\b', rest.split('[',1)[0])
    if op in ('ldp','ldpsw','stp'): width=sum(reg_size(r) for r in regs[:2]) if regs else 16
    elif regs: width=reg_size(regs[0])
    elif op.endswith('b'): width=1
    elif op.endswith('h'): width=2
    else: width=8
    return kind, base, off, width

def overlaps(o,w,lo,hi): return not (o+w<=lo or o>=hi)

def scan_after(lines, idx, max_after=220):
    aliases={'x0':0}; events=[]; first40=firsttail=st40=sttail=None; firstcall=None
    for line in lines[idx+1:idx+1+max_after]:
        a=parse_addr(line); t=instr(line)
        if a is None: continue
        m=re.match(r'mov\s+(x\d+),\s*(x\d+)', t)
        if m:
            dst,src=m.groups()
            if src in aliases:
                aliases[dst]=aliases[src]
            else:
                aliases.pop(dst, None)
        m=re.match(r'add\s+(x\d+),\s*(x\d+),\s*#(0x[0-9a-f]+|\d+)', t)
        if m:
            dst,src,imm=m.groups();
            if src in aliases: aliases[dst]=aliases[src]+int(imm,0)
            else: aliases.pop(dst,None)
        acc=mem_access(t)
        if acc:
            kind,b,o,w=acc
            if b in aliases:
                ro=aliases[b]+o
                if overlaps(ro,w,WATCH_LO,WATCH_HI):
                    ev=(a,kind,ro,w,t); events.append(ev)
                    if overlaps(ro,w,FIELD_LO,FIELD_HI):
                        first40=first40 or ev
                        if kind=='store' and not st40: st40=ev
                    if overlaps(ro,w,TAIL_LO,TAIL_HI):
                        firsttail=firsttail or ev
                        if kind=='store' and not sttail: sttail=ev
        if firstcall is None and re.search(r'\bbl\s+0x', t):
            firstcall=(a,t)
        if re.match(r'ret\b', t):
            break
    return events, first40, firsttail, st40, sttail, firstcall

def fmt(ev):
    if not ev: return '<none>'
    a,k,o,w,t=ev
    return f'`0x{a:x}` {k} `[+0x{o:x}..+0x{o+w-1:x}]` `{t}`'

def main():
    dis=ensure_dis(); lines=dis.read_text(errors='ignore').splitlines(); exps=exports()
    rows=[]; allhits=0
    for i,l in enumerate(lines):
        a=parse_addr(l); t=instr(l); tgt=call_target(t)
        if a is None or tgt not in TARGETS: continue
        allhits+=1
        name,sreg=TARGETS[tgt]
        size, clue=size_clues_before(lines,i,sreg)
        events,f40,ftail,st40,sttail,firstcall=scan_after(lines,i)
        keep=False
        reason=[]
        if size is not None and BUCKET_LO <= size <= BUCKET_HI:
            keep=True; reason.append('constant kmalloc-96 request')
        if size is None and (events or any(x in clue for x in ['0x4','0x5','cmp','sub','add','lsl','ubfx'])):
            keep=True; reason.append('variable/guarded request; manual bucket check')
        if events:
            keep=True; reason.append('+0x38..+0x5f local access')
        if not keep: continue
        cls=[]
        if sttail: cls.append('tail overwritten locally/hidden')
        elif size is not None and size < 0x48: cls.append('secret tail would survive initializer if no hidden helper')
        elif size is not None and size >= 0x48: cls.append('request covers driver tail boundary; preservation depends on actual writes/copy')
        if st40: cls.append('+0x40 overwritten after allocation')
        elif f40: cls.append('+0x40 consumed/read')
        rows.append((a,name,size,nearest(exps,a),clue,f40,ftail,firstcall,'; '.join(cls) or '; '.join(reason)))
    out=[]
    out.append('# Missing kmalloc-family scan\n')
    out.append('This pass audits size-in-`x0` kmalloc families that prior exact-cache scans either did not include or mislabeled.  In this Image, raw `0xf5df0` is `__kmalloc_noprof`; raw `0xf6004` is `__kmalloc_node_track_caller_noprof`, not `__kmalloc_noprof`.  Rows are static triage only; variable-size rows require live reachability/reclaim probes.\n')
    out.append(f'Total calls to audited allocators: `{allhits}`; focused rows below: `{len(rows)}`.\n')
    out.append('| call raw | allocator | local size | nearest export | size setup clues | first +0x40 event | first tail event | first later call | assessment |')
    out.append('|---:|---|---:|---|---|---|---|---|---|')
    for a,name,size,near,clue,f40,ftail,firstcall,cls in rows:
        fc='<none>' if not firstcall else f'`0x{firstcall[0]:x}` `{firstcall[1]}`'
        out.append(f'| `0x{a:x}` | `{name}` | {hex(size) if size is not None else "var"} | `{near}` | {clue[:220].replace("|","/")} | {fmt(f40)} | {fmt(ftail)} | {fc} | {cls} |')
    (HERE/'missing_kmalloc_family_scan.md').write_text('\n'.join(out)+'\n')
    print('\n'.join(out[:40]))
    print(f'\nwrote {HERE/"missing_kmalloc_family_scan.md"}')
if __name__=='__main__': main()
