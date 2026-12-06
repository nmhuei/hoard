#!/usr/bin/env python3
from pathlib import Path


HOST_ROOT = Path("/work") if (Path("/work") / "solve" / "attempt-codex-03").exists() else Path.cwd()
CONTAINER_ROOT = Path("/work")
ATTEMPT = HOST_ROOT / "solve" / "attempt-codex-03"
SRC = ATTEMPT / "work/dist-extract/dist/bin/whcms-init"
OUT = ATTEMPT / "whcms-init-hook"
HOOK_IN_CONTAINER = CONTAINER_ROOT / "solve" / "attempt-codex-03" / "hook_init_deep.js"

MARKERS = [
    b"// /////////////////////////////////////////////////////////////////\n// PATCH CHILD_PROCESS /////////////////////////////////////////////\n// /////////////////////////////////////////////////////////////////",
    b"// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT",
]


def main() -> None:
    data = bytearray(SRC.read_bytes())
    for marker in MARKERS:
        start = data.find(marker)
        if start >= 0:
            break
    else:
        raise SystemExit("pkg prelude marker not found")
    inj = f"Module._load({str(HOOK_IN_CONTAINER)!r},null,true);\n".encode()
    if len(inj) > len(marker):
        raise SystemExit("hook injection is too long")
    data[start : start + len(inj)] = inj
    data[start + len(inj) : start + len(marker)] = b" " * (len(marker) - len(inj))
    OUT.write_bytes(data)
    OUT.chmod(0o755)
    print(f"wrote {OUT} injection_offset={start} hook={HOOK_IN_CONTAINER}")


if __name__ == "__main__":
    main()
