#!/usr/bin/env python3
from pathlib import Path
import struct
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parent
DLL = ROOT / "extracted/GameAssembly.dll"
OUT = ROOT / "logs/custom_disasm.txt"

METHOD_PTR_ARRAY_FILE = 0x1fe4f48
METHODS = [
    ("ApproachRingAudit.WarmChartCache", 0x181cb),
    ("ApproachRingAudit.RebuildTimingSeal", 0x181cc),
    ("ApproachRingAudit.VerifyJudgementSeal", 0x181cd),
    ("ApproachRingAudit.Ledger", 0x181ce),
    ("ApproachRingAudit.Rol", 0x181cf),
    ("ApproachRingAudit..cctor", 0x181d0),
    ("ChartFalseVault.TryOpen", 0x181d1),
    ("ChartFalseVault.Touch", 0x181d2),
    ("ChartFalseVault..cctor", 0x181d3),
    ("ChartLaneMath.Mix", 0x181d4),
    ("ChartLaneMath.Rol", 0x181d5),
    ("ChartLaneMath.Signature", 0x181d6),
    ("ChartLaneMath.Decode", 0x181d7),
    ("ChartLaneMath.SlowFold", 0x181d8),
    ("ChartLongHashGate.TryOpen", 0x181d9),
    ("ChartLongHashGate.SameDigest", 0x181da),
    ("ChartLongHashGate.Read32", 0x181db),
    ("ChartLongHashGate..cctor", 0x181dc),
    ("ChartRuntimeBootstrap.Boot", 0x181dd),
    ("ChartRuntimeBootstrap.Awake", 0x181de),
    ("ChartRuntimeBootstrap.BuildUi", 0x181df),
    ("ChartRuntimeBootstrap.CheckHiddenValue", 0x181e0),
    ("ChartRuntimeBootstrap.DecodeCachedResult", 0x181e1),
    ("ChartRuntimeBootstrap.ChartSignature", 0x181e2),
    ("ChartRuntimeBootstrap.ApproachSalt", 0x181e3),
    ("ChartRuntimeBootstrap.Next32", 0x181e4),
    ("ChartRuntimeBootstrap.Rol", 0x181e5),
    ("ChartRuntimeBootstrap.CreatePanel", 0x181e6),
    ("ChartRuntimeBootstrap.CreateText", 0x181e7),
    ("ChartRuntimeBootstrap.CreateButton", 0x181e8),
    ("ChartRuntimeBootstrap.CreateInput", 0x181e9),
    ("ChartRuntimeBootstrap..ctor", 0x181ea),
    ("ChartRuntimeBootstrap..cctor", 0x181eb),
    ("ChartRuntimeBootstrap.BuildUiCallback", 0x181ec),
    ("TimingWindowNodeBase.Eval", 0x181ed),
    ("TimingWindowNode00.ctor", 0x181ee),
    ("TimingWindowNode01.Eval", 0x181ef),
]

def main():
    data = DLL.read_bytes()
    pe = pefile.PE(str(DLL), fast_load=True)
    image = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\0").decode("ascii", "replace")
        va0 = image + s.VirtualAddress
        va1 = va0 + max(s.Misc_VirtualSize, s.SizeOfRawData)
        sections.append((name, va0, va1, s.PointerToRawData, s.SizeOfRawData))
    def va_to_off(va):
        for name, va0, va1, raw0, rawsz in sections:
            if va0 <= va < va1:
                return raw0 + (va - va0)
        return None
    ptrs = {}
    for name, idx in METHODS:
        ptrs[name] = struct.unpack_from("<Q", data, METHOD_PTR_ARRAY_FILE + idx * 8)[0]
    all_targets = sorted(set(p for p in ptrs.values() if p))
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    lines = []
    for name, idx in METHODS:
        va = ptrs[name]
        off = va_to_off(va)
        nxts = [x for x in all_targets if x > va]
        stop_va = nxts[0] if nxts else va + 0x500
        size = min(stop_va - va, 0x900)
        if off is None:
            lines.append(f"== {name} idx=0x{idx:x} va=0x{va:x} off=None ==")
            continue
        blob = data[off:off+size]
        lines.append(f"\n== {name} idx=0x{idx:x} va=0x{va:x} off=0x{off:x} size=0x{size:x} ==")
        for ins in md.disasm(blob, va):
            lines.append(f"0x{ins.address:x}: {ins.mnemonic:7s} {ins.op_str}")
            if ins.mnemonic == "ret":
                # Keep a little after early rets for cold branches, but avoid huge dumps.
                pass
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines[:500]))

if __name__ == "__main__":
    main()
