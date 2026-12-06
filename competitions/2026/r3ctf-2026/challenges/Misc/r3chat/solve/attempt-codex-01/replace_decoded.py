#!/usr/bin/env python3
import re
import sys
from pathlib import Path


def load_map(path):
    out = {}
    for line in Path(path).read_text(errors="ignore").splitlines():
        m = re.match(r"^([0-9a-f]+)\s+(.*)$", line)
        if m:
            out[int(m.group(1), 16)] = m.group(2)
    return out


def main():
    src_path, map_path, dst_path = map(Path, sys.argv[1:4])
    src = src_path.read_text(errors="ignore")
    m = re.search(r"DECODER\s+(_0x[0-9a-f]+)", map_path.read_text(errors="ignore"))
    if not m:
        raise SystemExit("no decoder")
    decoder = m.group(1)
    decoders = {decoder}
    for a in re.finditer(rf"(?:const|let|var)\s+(_0x[0-9a-f]+)\s*=\s*{re.escape(decoder)}\b", src):
        decoders.add(a.group(1))
    table = load_map(map_path)

    def repl(match):
        key = int(match.group(1), 16 if match.group(1).startswith("0x") else 10)
        if key in table:
            return repr(table[key])
        return match.group(0)

    for name in sorted(decoders, key=len, reverse=True):
        src = re.sub(rf"{re.escape(name)}\((0x[0-9a-fA-F]+|\d+)\)", repl, src)
    dst_path.write_text(src)


if __name__ == "__main__":
    main()
