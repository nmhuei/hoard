#!/usr/bin/env bash
set -euo pipefail
base='http://challenges.ringzer0ctf.com:10358/image/848bedc8841241cf5f6ba94dd97c9e20'
mkdir -p images
for name in cow potato carot goat; do
  curl -fsS "$base/$name.png" -o "images/$name.png"
done
for f in images/*.png; do
  echo "=== $f"
  file "$f"
  python3 - "$f" <<'PY'
import re, sys, zlib
from pathlib import Path
p=Path(sys.argv[1])
b=p.read_bytes()
print("size", len(b), "sha256_prefix", __import__("hashlib").sha256(b).hexdigest()[:16])
for m in re.finditer(rb"(FLAG-[A-Za-z0-9_.:-]+|[A-Z0-9_]+\{[^}]+\})", b):
    print("raw_flag", m.group(0).decode(errors="replace"))
i=8
while i+8 <= len(b):
    n=int.from_bytes(b[i:i+4],"big"); typ=b[i+4:i+8]; data=b[i+8:i+8+n]
    print("chunk", typ.decode(errors="replace"), n)
    if typ in (b"tEXt", b"zTXt", b"iTXt"):
        print(data[:80])
        if typ == b"zTXt":
            nul=data.find(b"\0")
            if nul >= 0 and len(data) > nul+2:
                try:
                    dec=zlib.decompress(data[nul+2:])
                    print("ztext_decoded_prefix", dec[:500])
                    for m in re.finditer(rb"(FLAG-[A-Za-z0-9_.:-]+|[A-Z0-9_]+\{[^}]+\})", dec):
                        print("ztext_flag", m.group(0).decode(errors="replace"))
                except Exception as e:
                    print("ztext_decompress_error", e)
    i += 12+n
PY
  if command -v exiftool >/dev/null 2>&1; then exiftool "$f" | sed -n '1,120p'; fi
  strings -a "$f" | rg -i 'flag|pass|admin|secret|login|comment|exif|profile' || true
done
