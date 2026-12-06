#!/usr/bin/env python3
import argparse
import json
import os
import re
import struct
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = ROOT / "solve" / "attempt-codex-09"
OUT = ATTEMPT / "whws_guard_vm_decode"
ELF = ROOT / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
OBJDUMP = ROOT / "solve" / "attempt-codex-03" / "whws_inner_static" / "objdump-d.txt"
HANDLER_SUMMARY = ROOT / "solve" / "attempt-codex-03" / "whws_inner_static" / "handler_logic_summary.json"
WEB_REPORT = ROOT / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness" / "report.json"

MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF

SECTIONS = {
    ".whcms.shell": (0x00D6A0, 0x40),
    ".whcms.vm2": (0x00D6E0, 0x30),
    ".whcms.aiwire": (0x010720, 0x6E5),
    ".whcms.shape": (0x010E20, 0x28),
}


def u32(x):
    return x & MASK32


def u64(x):
    return x & MASK64


def sar_signed_32(x, bits):
    x = u32(x)
    if x & 0x80000000:
        x -= 0x100000000
    return u32(x >> bits)


def ror32(x, n):
    x = u32(x)
    return u32((x >> n) | ((x << (32 - n)) & MASK32))


def xorshift_mix(arg):
    eax = u32(arg)
    ecx = eax
    eax = u32(eax << 13)
    eax ^= ecx
    edi = u32(eax >> 17)
    edi ^= eax
    edx = u32(edi << 5)
    eax = edx ^ edi
    if edx == edi:
        eax = 0x4D595DF4
    return u32(eax)


def printable_preview(data, limit=96):
    out = []
    for b in data[:limit]:
        if 32 <= b <= 126:
            out.append(chr(b))
        elif b in (9, 10, 13):
            out.append("\\n" if b == 10 else "\\t" if b == 9 else "\\r")
        else:
            out.append(".")
    return "".join(out)


def load_sections():
    blob = ELF.read_bytes()
    return {name: blob[off : off + size] for name, (off, size) in SECTIONS.items()}


def emulate_guard(pid, clock_value=0, anti_value=0, mmap_base=0):
    sections = load_sections()
    shell = sections[".whcms.shell"]
    vm2 = sections[".whcms.vm2"]
    aiwire = sections[".whcms.aiwire"]

    pid_seed = u32(pid ^ 0x13579BDF)
    scratch = bytearray(0x1000)

    for i in range(0x30):
        edi = shell[i] + i + pid_seed
        scratch[i] = vm2[i] ^ (xorshift_mix(edi) & 0xFF)

    for i in range(0x40):
        edi = shell[i] ^ pid_seed
        scratch[0x30 + i] = shell[i] ^ ((xorshift_mix(edi) >> 11) & 0xFF)

    r13 = 0x6D5A56DA
    r10 = 0x7810E5A3
    r9 = 0x2F3C91B7
    r8 = 0
    trace = []
    default_exit = False
    case13_failures = 0

    for step in range(0x7FF):
        ecx = r8 & MASK32
        eax = r13
        r15 = r8 + 1
        shift = (ecx & 3) << 3
        opcode = ((eax >> shift) ^ scratch[r8]) & 0xFF
        case = opcode & 0xF
        if case > 0xE:
            default_exit = True
            trace.append({"step": step, "r8": r8, "case": case, "reason": "case>14"})
            break
        if len(trace) < 64:
            trace.append(
                {
                    "step": step,
                    "r8": r8,
                    "case": case,
                    "opcode": opcode,
                    "r13": f"{r13:08x}",
                    "r10": f"{r10:08x}",
                    "r9": f"{r9:08x}",
                }
            )

        if case == 13:
            if u32(r13 ^ r9 ^ r10) != 0x21424344:
                case13_failures += 1
                r8 = r15
            else:
                r8 = 0
        elif case == 12:
            r10 ^= xorshift_mix(u32(r9 + r15))
            r8 = r15
        elif case == 11:
            r9 = u32(r9 + u32(r13 ^ r10))
            r8 = r15
        elif case == 10:
            r13 ^= u32(clock_value & 0xFFFF)
            r8 = r15
        elif case == 9:
            r10 = u32(r10 + ((mmap_base & MASK64) >> 4))
            r8 = r15
        elif case == 8:
            r9 = ror32(r9, 3)
            r8 = r15
        elif case == 7:
            idx = u32(r15 + r9) & 0x3F
            r13 = xorshift_mix(u32(shell[idx] ^ u32(r13 ^ r10)))
            r8 = r15
        elif case == 6:
            idx = r15 % 0x30
            r10 ^= u32(scratch[idx] + u32(r13 + r9))
            r8 += 2
        elif case == 5:
            idx = r15 % 0x30
            r8 = r15 + (scratch[idx] & 3)
        elif case == 4:
            r9 = u32(r9 + u32((-anti_value) ^ 0x5A5AA5A5))
            r8 = r15
        elif case == 3:
            idx = r15 % 0x30
            shift = (ecx & 3) << 3
            r13 ^= u32((aiwire[scratch[idx]] if scratch[idx] < len(aiwire) else 0) << shift)
            r8 += 2
        elif case == 2:
            eax = ecx & 7
            left = u32(r10 << (eax + 1))
            right_shift = 31 - eax
            r10 = u32(left | (r10 >> right_shift))
            r8 = r15
        elif case == 1:
            idx = r15 % 0x30
            r9 ^= xorshift_mix(u32(scratch[idx] + r13))
            r8 += 2
        elif case == 0:
            idx = r15 % 0x30
            div_input = u64(r9 + r8)
            offset = div_input % 0x6E5
            r13 = u32(r13 + scratch[idx] + aiwire[offset])
            r8 += 2
        elif case == 14:
            r13 = u32(r13 + 0x10101987)
            r8 = r15

        if r8 > 0x2F:
            default_exit = True
            trace.append({"step": step, "r8": r8, "case": case, "reason": "r8>0x2f"})
            break

    final_key = u64(((r13 & MASK32) << 32) ^ u32(r9 ^ r10) ^ 0x9E3779B97F4A7C15)
    return {
        "pid": pid,
        "clock_value": clock_value,
        "anti_value": anti_value,
        "mmap_base": mmap_base,
        "vm_first_48_hex": scratch[:0x30].hex(),
        "vm_first_48_preview": printable_preview(scratch[:0x30], 0x30),
        "decoded_shell_hex": scratch[0x30 : 0x70].hex(),
        "decoded_shell_preview": printable_preview(scratch[0x30 : 0x70], 0x40),
        "trace_first": trace,
        "final_r13": f"{r13:08x}",
        "final_r10": f"{r10:08x}",
        "final_r9": f"{r9:08x}",
        "final_key": f"{final_key:016x}",
        "final_key_mask_3e0": f"{final_key & 0x3E0:03x}",
        "would_trigger_canary_path": (final_key & 0x3E0) == 0x220,
        "default_exit": default_exit,
        "case13_failures": case13_failures,
    }


def decode_shape(shape):
    # The section begins with bytes that look like fake ELF magic plus short x86-64 stubs.
    # This is a structural dump only, not execution.
    return {
        "hex": shape.hex(),
        "preview": printable_preview(shape, len(shape)),
        "contains_elf_magic": shape.startswith(b"\x7fELF"),
        "x86_notes": [
            "488d05ebffffff = lea rax,[rip-0x15], pointing back near section start",
            "e9f5ffffff = short backward jmp by 0xb bytes into that loop region",
            "0f0bcccc = ud2; int3; int3 marker",
            "554889e5 = push rbp; mov rbp,rsp after marker",
        ],
    }


def collect_static_context():
    out = {}
    if HANDLER_SUMMARY.exists():
        out["handler_summary"] = json.loads(HANDLER_SUMMARY.read_text())
    if WEB_REPORT.exists():
        web = json.loads(WEB_REPORT.read_text())
        routes = []
        for route in web.get("routeLog", []):
            args = route.get("args", [])
            if args and isinstance(args[0], str) and args[0].startswith("/"):
                routes.append(
                    {
                        "method": route.get("method"),
                        "path": args[0],
                        "middlewares": args[1:],
                        "requires_login": any("requireLogin" in str(a) for a in args[1:]),
                    }
                )
        requires = sorted(
            {
                entry.get("request")
                for entry in web.get("requireLog", [])
                if entry.get("from") == "/snapshot/chal/src/server.js"
            }
        )
        out["web_server_requires"] = requires
        out["web_routes"] = routes
    if OBJDUMP.exists():
        txt = OBJDUMP.read_text(errors="replace")
        out["native_mentions"] = {
            "readflag": bool(re.search(r"readflag", txt, re.I)),
            "flag_path": bool(re.search(r"/flag|flag\\.txt", txt, re.I)),
            "system_import": "system" in txt,
            "execve_import": "execve" in txt,
            "shell_section": ".whcms.shell" in txt,
            "shape_section": ".whcms.shape" in txt,
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pid", type=int, default=os.getpid())
    ap.add_argument("--pid-start", type=int, default=1)
    ap.add_argument("--pid-end", type=int, default=4096)
    ap.add_argument("--clock", type=int, default=0)
    ap.add_argument("--anti", type=int, default=0)
    ap.add_argument("--mmap-base", type=lambda s: int(s, 0), default=0)
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    sections = load_sections()
    selected = emulate_guard(args.pid, args.clock, args.anti, args.mmap_base)

    sweep = []
    for pid in range(args.pid_start, args.pid_end + 1):
        item = emulate_guard(pid, args.clock, args.anti, args.mmap_base)
        sweep.append(
            {
                "pid": pid,
                "vm_preview": item["vm_first_48_preview"],
                "decoded_shell_preview": item["decoded_shell_preview"],
                "final_key": item["final_key"],
                "mask": item["final_key_mask_3e0"],
                "canary": item["would_trigger_canary_path"],
                "default_exit": item["default_exit"],
                "case13_failures": item["case13_failures"],
            }
        )

    interesting = [
        row
        for row in sweep
        if row["canary"]
        or re.search(r"[A-Za-z0-9_/{]{8,}", row["vm_preview"])
        or re.search(r"[A-Za-z0-9_/{]{8,}", row["decoded_shell_preview"])
    ][:200]

    report = {
        "inputs": {
            "elf": str(ELF.relative_to(ROOT)),
            "pid": args.pid,
            "pid_range": [args.pid_start, args.pid_end],
            "clock": args.clock,
            "anti": args.anti,
            "mmap_base": args.mmap_base,
        },
        "section_hex": {name: data.hex() for name, data in sections.items()},
        "selected": selected,
        "shape": decode_shape(sections[".whcms.shape"]),
        "sweep_counts": {
            "total": len(sweep),
            "canary_mask_hits": sum(1 for row in sweep if row["canary"]),
            "interesting_preview_hits_capped": len(interesting),
        },
        "interesting_pid_rows": interesting,
        "static_context": collect_static_context(),
    }

    (OUT / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    summary = {
        "selected_pid": args.pid,
        "selected_final_key": selected["final_key"],
        "selected_mask": selected["final_key_mask_3e0"],
        "selected_canary": selected["would_trigger_canary_path"],
        "selected_vm_preview": selected["vm_first_48_preview"],
        "selected_decoded_shell_preview": selected["decoded_shell_preview"],
        "shape_contains_elf_magic": report["shape"]["contains_elf_magic"],
        "sweep_counts": report["sweep_counts"],
        "native_mentions": report["static_context"].get("native_mentions", {}),
        "web_routes": report["static_context"].get("web_routes", []),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True))
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
