#!/usr/bin/env python3
from __future__ import annotations

import argparse
import heapq
import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "guard_shell_semantics_scan"
ELF = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"

SECTIONS = {
    ".whcms.shell": (0x00D6A0, 0x40),
    ".whcms.vm2": (0x00D6E0, 0x30),
}

MASK32 = 0xFFFFFFFF


def u32(x: int) -> int:
    return x & MASK32


def xorshift_mix(arg: int) -> int:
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


def load_sections() -> tuple[bytes, bytes]:
    blob = ELF.read_bytes()
    return tuple(blob[off : off + size] for off, size in SECTIONS.values())  # type: ignore[return-value]


def decode_for_pid(shell: bytes, vm2: bytes, pid: int) -> tuple[bytes, bytes]:
    pid_seed = u32(pid ^ 0x13579BDF)
    vm = bytearray(0x30)
    decoded_shell = bytearray(0x40)
    for i in range(0x30):
        edi = shell[i] + i + pid_seed
        vm[i] = vm2[i] ^ (xorshift_mix(edi) & 0xFF)
    for i in range(0x40):
        edi = shell[i] ^ pid_seed
        decoded_shell[i] = shell[i] ^ ((xorshift_mix(edi) >> 11) & 0xFF)
    return bytes(vm), bytes(decoded_shell)


def preview(data: bytes) -> str:
    out = []
    for b in data:
        if 32 <= b <= 126:
            out.append(chr(b))
        elif b in (9, 10, 13):
            out.append("\\n" if b == 10 else "\\t" if b == 9 else "\\r")
        else:
            out.append(".")
    return "".join(out)


def score_blob(data: bytes) -> tuple[int, list[str]]:
    score = 0
    reasons: list[str] = []
    needles = [
        (b"/bin", 80, "slash-bin"),
        (b"/sh", 60, "slash-sh"),
        (b"sh\x00", 45, "sh-nul"),
        (b"flag", 120, "flag"),
        (b"read", 55, "read"),
        (b"cat", 35, "cat"),
        (b"exec", 45, "exec"),
        (b"NHNC", 120, "NHNC"),
        (b"\x7fELF", 100, "ELF"),
        (b"\x0f\x05", 45, "syscall"),
        (b"\xcd\x80", 45, "int80"),
        (b"\x48\x31", 20, "xor64"),
        (b"\x48\x89", 18, "mov64"),
        (b"\x48\x8d", 18, "lea64"),
        (b"\x31\xc0", 12, "xor-eax"),
        (b"\x31\xff", 12, "xor-edi"),
        (b"\x6a\x3b", 30, "push-execve"),
        (b"\x59\x0f\x05", 50, "pop-syscall"),
    ]
    low = data.lower()
    for needle, value, label in needles:
        if needle.lower() in low:
            score += value
            reasons.append(label)
    printable = sum(1 for b in data if 32 <= b <= 126)
    nulls = data.count(0)
    if printable >= 28:
        score += printable
        reasons.append(f"printable{printable}")
    if nulls >= 4:
        score += min(nulls, 12)
        reasons.append(f"nulls{nulls}")
    return score, reasons


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--end", type=int, default=1_000_000)
    ap.add_argument("--top", type=int, default=80)
    args = ap.parse_args()

    shell, vm2 = load_sections()
    top: list[tuple[int, int, dict]] = []
    hits: list[dict] = []
    for pid in range(args.start, args.end + 1):
        vm, dec = decode_for_pid(shell, vm2, pid)
        dec_score, dec_reasons = score_blob(dec)
        vm_score, vm_reasons = score_blob(vm)
        score = dec_score + vm_score
        if score:
            row = {
                "pid": pid,
                "score": score,
                "decoded_shell_score": dec_score,
                "decoded_shell_reasons": dec_reasons,
                "decoded_shell_hex": dec.hex(),
                "decoded_shell_preview": preview(dec),
                "vm_score": vm_score,
                "vm_reasons": vm_reasons,
                "vm_hex": vm.hex(),
                "vm_preview": preview(vm),
            }
            if any(r in dec_reasons + vm_reasons for r in ["slash-bin", "flag", "read", "exec", "NHNC", "ELF", "syscall", "int80"]):
                hits.append(row)
            heapq.heappush(top, (score, pid, row))
            if len(top) > args.top:
                heapq.heappop(top)
    ranked = [row for _score, _pid, row in sorted(top, reverse=True)]
    summary = {
        "pid_range": [args.start, args.end],
        "ranked_count": len(ranked),
        "semantic_hit_count": len(hits),
        "semantic_hits_preview": hits[:30],
        "top": ranked[:30],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "ranked.json").write_text(json.dumps(ranked, indent=2) + "\n")
    (OUT / "semantic_hits.json").write_text(json.dumps(hits, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
