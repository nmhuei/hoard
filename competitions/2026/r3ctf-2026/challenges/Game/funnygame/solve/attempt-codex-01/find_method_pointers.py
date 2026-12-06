#!/usr/bin/env python3
from pathlib import Path
import struct
import pefile

ROOT = Path(__file__).resolve().parent
DLL = ROOT / "extracted/GameAssembly.dll"
OUT = ROOT / "logs/method_pointer_candidates.txt"

CUSTOM = {
    "ApproachRingAudit.WarmChartCache": 0x181cb,
    "ApproachRingAudit.RebuildTimingSeal": 0x181cc,
    "ApproachRingAudit.VerifyJudgementSeal": 0x181cd,
    "ApproachRingAudit.Ledger": 0x181ce,
    "ChartFalseVault.TryOpen": 0x181cf,
    "ChartLaneMath.Mix": 0x181d3,
    "ChartLaneMath.Rol": 0x181d4,
    "ChartLaneMath.Signature": 0x181d5,
    "ChartLaneMath.Decode": 0x181d6,
    "ChartLaneMath.SlowFold": 0x181d7,
    "ChartLongHashGate.TryOpen": 0x181d7,
    "ChartLongHashGate.SameDigest": 0x181d8,
    "ChartLongHashGate.Read32": 0x181d9,
    "ChartRuntimeBootstrap.Boot": 0x181db,
}

def main():
    pe = pefile.PE(str(DLL), fast_load=True)
    image = pe.OPTIONAL_HEADER.ImageBase
    sections = []
    text_ranges = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\0").decode("ascii", "replace")
        va0 = image + s.VirtualAddress
        va1 = va0 + max(s.Misc_VirtualSize, s.SizeOfRawData)
        raw0 = s.PointerToRawData
        raw1 = raw0 + s.SizeOfRawData
        sections.append((name, va0, va1, raw0, raw1))
        if name in (".text", "il2cpp"):
            text_ranges.append((va0, va1))
    data = DLL.read_bytes()
    def in_text(x):
        return any(a <= x < b for a, b in text_ranges)
    def va_to_off(va):
        for name, va0, va1, raw0, raw1 in sections:
            if va0 <= va < va1:
                return raw0 + (va - va0)
        return None
    runs = []
    for name, va0, va1, raw0, raw1 in sections:
        if name not in (".rdata", ".data"):
            continue
        run_start = None
        run_len = 0
        off = raw0
        while off + 8 <= raw1 and off + 8 <= len(data):
            val = struct.unpack_from("<Q", data, off)[0]
            ok = val == 0 or in_text(val)
            if ok:
                if run_start is None:
                    run_start = off
                    run_len = 1
                else:
                    run_len += 1
            else:
                if run_start is not None and run_len >= 1000:
                    runs.append((run_len, run_start, name))
                run_start = None
                run_len = 0
            off += 8
        if run_start is not None and run_len >= 1000:
            runs.append((run_len, run_start, name))
    runs.sort(reverse=True)
    lines = [f"image=0x{image:x}", "sections=" + repr(sections), "runs:"]
    for run_len, off, sec in runs[:30]:
        va = None
        for name, va0, va1, raw0, raw1 in sections:
            if raw0 <= off < raw1:
                va = va0 + (off - raw0)
        lines.append(f"run {sec} file=0x{off:x} va=0x{va:x} len={run_len}")
        for cname, idx in CUSTOM.items():
            poff = off + idx * 8
            if poff + 8 <= len(data):
                ptr = struct.unpack_from("<Q", data, poff)[0]
                lines.append(f"  {cname:40s} idx=0x{idx:x} ptr=0x{ptr:x} file={va_to_off(ptr)}")
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines[:220]))

if __name__ == "__main__":
    main()
