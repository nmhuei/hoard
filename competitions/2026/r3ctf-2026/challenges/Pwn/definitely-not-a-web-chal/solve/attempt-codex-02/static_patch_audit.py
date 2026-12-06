#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HANDOUT = ROOT / "handout_extracted"


def diff_added(path: Path) -> list[str]:
    out: list[str] = []
    for line in path.read_text(errors="replace").splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            out.append(line[1:])
    return out


def struct_blocks(lines: list[str]) -> dict[str, list[str]]:
    blocks: dict[str, list[str]] = {}
    i = 0
    while i < len(lines):
        m = re.match(r"struct\s+(_zend_mm_\w+)\s*\{", lines[i].strip())
        if not m:
            i += 1
            continue
        name = m.group(1)
        body: list[str] = []
        depth = 1
        i += 1
        while i < len(lines) and depth:
            s = lines[i]
            depth += s.count("{") - s.count("}")
            if depth > 0:
                body.append(s)
            i += 1
        blocks[name] = body
    return blocks


def interesting_added_symbols(lines: list[str]) -> list[str]:
    pats = [
        r"zone_free_slot",
        r"ZEND_MM_RO_HEAP",
        r"mprotect",
        r"custom_heap",
        r"storage",
        r"tracked_allocs",
        r"shadow_key",
        r"chunks",
        r"heap_slot",
        r"ZEND_MM_CURRENT_ZONE",
    ]
    return [l for l in lines if any(re.search(p, l) for p in pats)]


def summarize_php_app() -> str:
    index = (HANDOUT / "index.php").read_text()
    docker = (HANDOUT / "Dockerfile").read_text()
    default = (HANDOUT / "default").read_text()
    ini = (HANDOUT / "php.ini").read_text()
    return "\n".join(
        [
            "== app ==",
            index.strip(),
            "",
            "== php.ini ==",
            ini.strip(),
            "",
            "== nginx fastcgi excerpt ==",
            "\n".join(l for l in default.splitlines() if "fastcgi" in l or "SCRIPT_FILENAME" in l),
            "",
            "== Dockerfile security-relevant ==",
            "\n".join(
                l
                for l in docker.splitlines()
                if any(x in l for x in ["/flag", "/readflag", "chmod", "chown", "useradd", "scripts"])
            ),
        ]
    )


def main() -> None:
    heap = diff_added(HANDOUT / "heap-isolation.patch")
    ro = diff_added(HANDOUT / "metadata-ro.patch")
    all_added = heap + ro
    blocks = struct_blocks(all_added)

    lines: list[str] = []
    lines.append(summarize_php_app())
    lines.append("\n== added allocator structs ==")
    for name in sorted(blocks):
        lines.append(f"-- {name} --")
        for entry in blocks[name]:
            if entry.strip() and not entry.strip().startswith("#"):
                lines.append(entry)
    lines.append("\n== interesting added patch lines ==")
    lines.extend(interesting_added_symbols(all_added))
    lines.append("\n== exploit implications ==")
    lines.append("* The public CNEXT custom_heap overwrite target is deliberately moved to zend_mm_ro_heap and mprotected read-only.")
    lines.append("* The still-writable metadata from the heap patch is zone_free_slot/free_slot/chunk zone links/tracked_allocs.")
    lines.append("* Any alternate allocator primitive should aim at writable per-zone freelists or later object-level function pointers, not custom_heap.")
    lines.append("* App-level path must escape md5_file hashing or make PHP execute /readflag; no direct eval/include surface exists in index.php.")

    out = ROOT / "static_patch_audit.out"
    out.write_text("\n".join(lines) + "\n")
    print(out)


if __name__ == "__main__":
    main()
