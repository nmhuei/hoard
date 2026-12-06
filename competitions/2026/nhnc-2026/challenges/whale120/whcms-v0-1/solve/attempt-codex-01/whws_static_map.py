#!/usr/bin/env python3
import argparse
import binascii
import json
import math
import os
import re
import shutil
import struct
import subprocess
import zipfile
from pathlib import Path


ELF_MAGIC = b"\x7fELF"


def shannon(data: bytes) -> float:
    if not data:
        return 0.0
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def run(cmd, cwd=None, timeout=30):
    try:
        p = subprocess.run(
            cmd,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout,
            check=False,
            text=True,
            errors="replace",
        )
        return {"cmd": cmd, "returncode": p.returncode, "output": p.stdout}
    except Exception as e:
        return {"cmd": cmd, "returncode": -999, "output": repr(e)}


def extract_zip(zip_path: Path, out_dir: Path) -> Path:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            name = info.filename
            if name.startswith("/") or ".." in Path(name).parts:
                raise ValueError(f"unsafe zip member: {name}")
            zf.extract(info, out_dir)
    candidates = list(out_dir.rglob("bin/whws"))
    if not candidates:
        raise FileNotFoundError("bin/whws not found after extraction")
    whws = candidates[0]
    whws.chmod(whws.stat().st_mode | 0o111)
    return whws


def parse_elf_sections(path: Path):
    data = path.read_bytes()
    if data[:4] != ELF_MAGIC:
        raise ValueError(f"{path} is not ELF")
    ei_class = data[4]
    ei_data = data[5]
    if ei_class != 2 or ei_data != 1:
        raise ValueError("only little-endian ELF64 supported")
    endian = "<"
    ehdr = struct.unpack_from(endian + "16sHHIQQQIHHHHHH", data, 0)
    e_shoff = ehdr[6]
    e_shentsize = ehdr[11]
    e_shnum = ehdr[12]
    e_shstrndx = ehdr[13]
    sections = []
    for i in range(e_shnum):
        off = e_shoff + i * e_shentsize
        fields = struct.unpack_from(endian + "IIQQQQIIQQ", data, off)
        sections.append(
            {
                "idx": i,
                "name_off": fields[0],
                "type": fields[1],
                "flags": fields[2],
                "addr": fields[3],
                "offset": fields[4],
                "size": fields[5],
                "link": fields[6],
                "info": fields[7],
                "align": fields[8],
                "entsize": fields[9],
            }
        )
    shstr = sections[e_shstrndx]
    names = data[shstr["offset"] : shstr["offset"] + shstr["size"]]
    for sec in sections:
        no = sec["name_off"]
        end = names.find(b"\x00", no)
        sec["name"] = names[no:end].decode("utf-8", "replace") if end >= 0 else ""
        blob = data[sec["offset"] : sec["offset"] + sec["size"]]
        sec["entropy"] = round(shannon(blob), 4)
        sec["sha256_8"] = binascii.hexlify(__import__("hashlib").sha256(blob).digest()[:8]).decode()
    return data, sections


def ascii_strings(data: bytes, min_len=4):
    pat = re.compile(rb"[\x20-\x7e]{" + str(min_len).encode() + rb",}")
    for m in pat.finditer(data):
        yield {"offset": m.start(), "s": m.group().decode("latin1")}


def dump_custom_sections(data: bytes, sections, out_dir: Path):
    sec_dir = out_dir / "sections"
    sec_dir.mkdir(parents=True, exist_ok=True)
    dumped = []
    for sec in sections:
        name = sec["name"] or f"section_{sec['idx']}"
        if name.startswith(".whcms") or sec["entropy"] > 7.5 or sec["size"] > 100000:
            safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("._") or f"section_{sec['idx']}"
            blob = data[sec["offset"] : sec["offset"] + sec["size"]]
            p = sec_dir / f"{sec['idx']:02d}_{safe}.bin"
            p.write_bytes(blob)
            dumped.append({**sec, "dump_path": str(p.relative_to(out_dir))})
    return dumped


def find_elfs(data: bytes):
    hits = []
    pos = 0
    while True:
        pos = data.find(ELF_MAGIC, pos)
        if pos < 0:
            return hits
        hits.append(pos)
        pos += 1


def tool_outputs(whws: Path, out_dir: Path):
    cmds = [
        ["file", str(whws)],
        ["readelf", "-h", str(whws)],
        ["readelf", "-SW", str(whws)],
        ["readelf", "-sW", str(whws)],
        ["readelf", "-rW", str(whws)],
        ["objdump", "-d", "-M", "intel", str(whws)],
        ["strings", "-a", "-tx", str(whws)],
    ]
    results = {}
    for cmd in cmds:
        name = cmd[0] + "_" + "_".join(c.replace("/", "_") for c in cmd[1:3] if not c.startswith(str(out_dir)))
        res = run(cmd, timeout=120)
        results[" ".join(cmd[:-1])] = {"returncode": res["returncode"]}
        (out_dir / f"{name}.txt").write_text(res["output"], errors="replace")
    return results


def interesting_string_hits(strings):
    needles = [
        "auth",
        "admin",
        "whale",
        "member",
        "process",
        "token",
        "role",
        "username",
        "sign",
        "verify",
        "uov",
        "secret",
        "ffmpeg",
        "readflag",
        "WHCMS",
        "sqlite",
        "socket",
        "json",
    ]
    hits = []
    for item in strings:
        low = item["s"].lower()
        if any(n.lower() in low for n in needles):
            hits.append(item)
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--attempt", default="solve/attempt-codex-01")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    work = attempt / "whws_static"
    out = work / "out"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    whws = extract_zip(root / "handout" / "dist.zip", work / "extract")
    data, sections = parse_elf_sections(whws)
    dumped = dump_custom_sections(data, sections, out)
    strings = list(ascii_strings(data, min_len=4))
    hits = interesting_string_hits(strings)
    tools = tool_outputs(whws, out)

    summary = {
        "whws": str(whws),
        "size": whws.stat().st_size,
        "embedded_elf_offsets": find_elfs(data),
        "section_count": len(sections),
        "sections": sections,
        "dumped_sections": dumped,
        "string_count": len(strings),
        "interesting_strings": hits[:500],
        "tool_outputs": tools,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2), errors="replace")
    (out / "interesting_strings.txt").write_text(
        "\n".join(f"{x['offset']:08x} {x['s']}" for x in hits), errors="replace"
    )

    print(f"whws={whws}")
    print(f"size={whws.stat().st_size}")
    print(f"sections={len(sections)} dumped={len(dumped)} strings={len(strings)} interesting={len(hits)}")
    print(f"embedded ELF offsets: {find_elfs(data)}")
    print("custom/high-entropy sections:")
    for sec in dumped:
        print(
            f"  idx={sec['idx']:02d} name={sec['name']} off=0x{sec['offset']:x} "
            f"size=0x{sec['size']:x} entropy={sec['entropy']} dump={sec['dump_path']}"
        )
    print("interesting strings:")
    for item in hits[:80]:
        print(f"  {item['offset']:08x} {item['s']}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
