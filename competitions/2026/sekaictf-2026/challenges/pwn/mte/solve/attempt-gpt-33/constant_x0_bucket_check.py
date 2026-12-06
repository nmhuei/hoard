#!/usr/bin/env python3
"""Forward constant-propagation sanity check for missed size-in-x0 kmalloc calls."""
from __future__ import annotations
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
DIS = ROOT / 'solve/attempt-gpt-20/work/Image.dis'
BASE = 0xffff800080000000
TARGETS = {
    0xf5df0:'__kmalloc_noprof',
    0xf5be4:'__kmalloc_node_noprof',
    0xf6004:'__kmalloc_node_track_caller_noprof',
    0xc2358:'__kvmalloc_node_noprof',
    0xc228c:'kmemdup_array',
    0xc2d80:'kvrealloc_noprof',
}

def instr(line: str) -> str:
    s=line.split(':',1)[1].strip() if ':' in line else line.strip()
    p=s.split('\t')
    if len(p)>=2 and re.fullmatch(r'[0-9a-f]{8}\s*',p[0].strip()):
        s=' '.join(x.strip() for x in p[1:] if x.strip())
    return s

def addr(line: str):
    m=re.match(r'\s*(?:ffff800080)?([0-9a-f]+):',line)
    if not m: return None
    a=int(m.group(1),16); return a-BASE if a>=BASE else a

def call(t: str):
    m=re.search(r'\bbl\s+0x(?:ffff800080)?([0-9a-f]+)',t)
    if not m: return None
    a=int(m.group(1),16); return a-BASE if a>=BASE else a

def norm(r: str) -> str:
    return 'x'+r[1:] if r.startswith('w') else r

def main():
    if not DIS.exists():
        raise SystemExit(f'missing cached disassembly {DIS}; run missing_kmalloc_family_scan.py first or generate Image.dis')
    lines=DIS.read_text(errors='ignore').splitlines()
    hits=[]; calls=0
    for i,l in enumerate(lines):
        c=call(instr(l)); a=addr(l)
        if c not in TARGETS: continue
        calls += 1
        regs={}; hist=[]
        for j in range(max(0,i-80),i):
            t=instr(lines[j]); aj=addr(lines[j])
            if re.search(r'\bbl\s+0x', t):
                for k in list(regs):
                    if re.fullmatch(r'x[0-7]', k): regs.pop(k,None)
            m=re.match(r'mov\s+([wx]\d+),\s*#(-?0x[0-9a-f]+|-?\d+)', t)
            if m:
                regs[norm(m.group(1))]=int(m.group(2),0); hist.append((aj,t,regs.get('x0'))); continue
            m=re.match(r'mov\s+([wx]\d+),\s*([wx]\d+)',t)
            if m:
                dst,src=norm(m.group(1)),norm(m.group(2)); regs[dst]=regs.get(src); hist.append((aj,t,regs.get('x0'))); continue
            m=re.match(r'(add|sub)\s+([wx]\d+),\s*([wx]\d+),\s*#(0x[0-9a-f]+|\d+)',t)
            if m:
                op,d,s,val=m.groups(); d=norm(d); s=norm(s); val=int(val,0)
                regs[d]=(regs[s]+val if op=='add' else regs[s]-val) if regs.get(s) is not None else None; hist.append((aj,t,regs.get('x0'))); continue
            m=re.match(r'lsl\s+([wx]\d+),\s*([wx]\d+),\s*#(0x[0-9a-f]+|\d+)',t)
            if m:
                d,s,sh=m.groups(); d=norm(d); s=norm(s); sh=int(sh,0)
                regs[d]=(regs[s]<<sh) if regs.get(s) is not None else None; hist.append((aj,t,regs.get('x0'))); continue
            m=re.match(r'\w+\s+([wx]\d+),', t)
            if m and not t.startswith(('cmp','ccmp','tst')):
                regs[norm(m.group(1))]=None
        val=regs.get('x0')
        if val is not None and 0x41 <= val <= 0x60:
            hits.append((a,TARGETS[c],val,hist[-8:]))
    out=[]
    out.append('# Constant x0 kmalloc-96 bucket check\n')
    out.append(f'Audited calls: `{calls}`. Constant-propagated size-in-`x0` hits in `0x41..0x60`: `{len(hits)}`.\n')
    for a,name,val,hist in hits:
        out.append(f'- `0x{a:x}` `{name}` size `{val:#x}`')
        for aj,t,x0 in hist:
            out.append(f'  - `0x{aj:x}` `{t}` -> x0={x0!r}')
    path=pathlib.Path(__file__).with_suffix('.md')
    path.write_text('\n'.join(out)+'\n')
    print('\n'.join(out))
if __name__=='__main__': main()
