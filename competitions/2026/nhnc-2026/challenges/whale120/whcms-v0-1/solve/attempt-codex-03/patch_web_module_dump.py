#!/usr/bin/env python3
from pathlib import Path


ROOT = Path.cwd()
ATTEMPT = ROOT / "solve" / "attempt-codex-03"
SRC = ATTEMPT / "work/dist-extract/dist/bin/whcms-web"
OUT = ATTEMPT / "whcms-web-module-dump"
HOOK = "/work/solve/attempt-codex-03/dump_module_sources_hook.js"


def main() -> None:
    data = bytearray(SRC.read_bytes())
    start = data.find(b"// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT")
    end = data.find(b"// set ENTRYPOINT here because", start)
    if start < 0 or end <= start:
        raise SystemExit("ENTRYPOINT marker not found")
    inj = f"Module._load({HOOK!r},null,true);\n".encode()
    if len(inj) > end - start:
        raise SystemExit("injection too long")
    data[start : start + len(inj)] = inj
    data[start + len(inj) : end] = b" " * (end - start - len(inj))
    OUT.write_bytes(data)
    OUT.chmod(0o755)
    print(f"wrote {OUT} offset={start}")


if __name__ == "__main__":
    main()
