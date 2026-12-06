#!/usr/bin/env python3
"""Minimal Go (1.18+) pclntab function-name->addr resolver + capstone disasm + xref.
Usage:
  godis.py funcs <substr>          list matching funcs + addrs
  godis.py dis <funcname>          disassemble a function (resolve string/call targets)
  godis.py xref <target_funcname>  find functions that CALL target
"""
import sys, struct
from elftools.elf.elffile import ELFFile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_OP_IMM

BIN = "/Users/jeromequeck/CTF/competitions/greycat-2026-qualifiers/challenges/red-flag/solve/image/rootfs/crm"

class GoBin:
    def __init__(self, path):
        self.f = open(path, "rb")
        self.elf = ELFFile(self.f)
        self.sections = {}
        for s in self.elf.iter_sections():
            self.sections[s.name] = s
        self._load_segments()
        self._parse_pclntab()

    def _load_segments(self):
        self.segs = []
        for seg in self.elf.iter_segments():
            if seg['p_type'] == 'PT_LOAD':
                self.segs.append((seg['p_vaddr'], seg['p_vaddr']+seg['p_filesz'],
                                  seg['p_offset'], seg.data()))

    def read(self, vaddr, n):
        for va, ve, off, data in self.segs:
            if va <= vaddr < ve:
                o = vaddr - va
                return data[o:o+n]
        return b""

    def cstr(self, vaddr, maxn=4096):
        b = self.read(vaddr, maxn)
        i = b.find(b"\x00")
        return b[:i] if i >= 0 else b

    def _find_pclntab(self):
        # search for magic in .gopclntab or rodata
        for name in (".gopclntab",):
            s = self.sections.get(name)
            if s:
                return s['sh_addr'], s.data()
        # fallback: scan rodata for magic
        magics = [b"\xf1\xff\xff\xff", b"\xf0\xff\xff\xff", b"\xfa\xff\xff\xff", b"\xfb\xff\xff\xff"]
        for sname in (".rodata", ".data.rel.ro"):
            s = self.sections.get(sname)
            if not s: continue
            d = s.data(); base = s['sh_addr']
            for m in magics:
                idx = d.find(m)
                while idx != -1:
                    if idx+8 < len(d) and d[idx+4]==0 and d[idx+5]==0:
                        return base+idx, d[idx:]
                    idx = d.find(m, idx+1)
        raise RuntimeError("pclntab not found")

    def _parse_pclntab(self):
        addr, d = self._find_pclntab()
        magic = d[:4]
        ptrsize = d[7]
        self.ptrsize = ptrsize
        def u(off): return struct.unpack("<Q", d[off:off+8])[0]
        # go1.18/1.20 header layout
        # offsets after 8-byte header: nfunc, nfiles, textStart, funcnameOffset, cuOffset, filetabOffset, pctabOffset, funcdataOffset(=functab)
        self.nfunc = u(8)
        textStart = u(8+2*ptrsize)
        funcnameOff = u(8+3*ptrsize)
        # funcdata/pclntab table offset is the 7th field
        funcdataOff = u(8+7*ptrsize)
        self.funcnametab = d[funcnameOff:]
        self.textStart = textStart
        # functab: pairs of (entryoffset, funcoff), each uint (textStart-relative offset, ptrsize? in go1.18 uses 4-byte? )
        # go1.18+: functab entries are uint32 offsets (textStart-relative). Determine entsize.
        self.d = d
        self.funcdataOff = funcdataOff
        self.funcs = []  # (vaddr, name)
        self._parse_functab()

    def _name_at(self, off):
        b = self.funcnametab[off:]
        i = b.find(b"\x00")
        return b[:i].decode("utf-8","replace")

    def _parse_functab(self):
        d = self.d; off = self.funcdataOff
        # functab: nfunc+1 entries; each entry = (func entry offset uint32, func struct offset uint32) for go1.18+
        # entry offsets are relative to textStart
        ent = 4  # go1.20 uses uint32
        for i in range(self.nfunc):
            base = off + i*2*ent
            entryoff = struct.unpack("<I", d[base:base+4])[0]
            funcoff = struct.unpack("<I", d[base+4:base+8])[0]
            vaddr = self.textStart + entryoff
            # _func struct: first field uintptr entry (or uint32 entryoff in 1.18+), then nameoff int32
            nameoff = struct.unpack("<i", d[off + funcoff + 4: off + funcoff + 8])[0]
            name = self._name_at(nameoff)
            self.funcs.append((vaddr, name))
        self.funcs.sort()
        self.byname = {}
        for j,(va,nm) in enumerate(self.funcs):
            self.byname.setdefault(nm, va)

    def func_end(self, vaddr):
        for j,(va,nm) in enumerate(self.funcs):
            if va == vaddr:
                return self.funcs[j+1][0] if j+1 < len(self.funcs) else va+0x4000
        return vaddr+0x1000

    def name_for_addr(self, addr):
        # binary search greatest va <= addr
        lo, hi = 0, len(self.funcs)
        while lo < hi:
            mid = (lo+hi)//2
            if self.funcs[mid][0] <= addr: lo = mid+1
            else: hi = mid
        if lo: return self.funcs[lo-1][1]
        return None

g = GoBin(BIN)
md = Cs(CS_ARCH_X86, CS_MODE_64); md.detail = True

def disasm_func(name):
    va = g.byname.get(name)
    if va is None:
        cands = [n for (a,n) in g.funcs if name in n]
        print("not found; candidates:", cands[:20]); return
    end = g.func_end(va)
    code = g.read(va, end-va)
    print(f"== {name} @ {hex(va)} (len {end-va}) ==")
    for ins in md.disasm(code, va):
        line = f"{ins.address:x}: {ins.mnemonic} {ins.op_str}"
        ann = ""
        # resolve RIP-relative loads -> string
        if "rip" in ins.op_str:
            try:
                disp = ins.disp
                tgt = ins.address + ins.size + disp
                s = g.cstr(tgt, 64)
                if s and all(32<=c<127 or c in (9,) for c in s[:24]):
                    ann = f"   ; '{s[:48].decode('latin1')}'  @{hex(tgt)}"
            except Exception: pass
        # resolve calls
        if ins.mnemonic in ("call","jmp") and ins.operands and ins.operands[0].type == CS_OP_IMM:
            tgt = ins.operands[0].imm
            nm = g.name_for_addr(tgt)
            if nm and g.byname.get(nm)==tgt:
                ann = f"   ; -> {nm}"
            elif nm:
                ann = f"   ; -> {nm}+{hex(tgt-g.byname.get(nm,tgt))}"
        print(line+ann)

def xref(target):
    tva = g.byname.get(target)
    if tva is None:
        cands=[n for (a,n) in g.funcs if target in n]; print("candidates:",cands[:20]); return
    callers=set()
    for va,nm in g.funcs:
        end=g.func_end(va)
        if end-va>0x6000: end=va+0x6000
        code=g.read(va,end-va)
        for ins in md.disasm(code,va):
            if ins.mnemonic in ("call","jmp") and ins.operands and ins.operands[0].type==CS_OP_IMM:
                if ins.operands[0].imm==tva:
                    callers.add(nm); break
    print(f"xref to {target} @ {hex(tva)}:")
    for c in sorted(callers): print("  ",c)

if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="funcs":
        sub=sys.argv[2]
        for va,nm in g.funcs:
            if sub in nm: print(f"{va:x} {nm}")
    elif cmd=="dis": disasm_func(sys.argv[2])
    elif cmd=="xref": xref(sys.argv[2])
