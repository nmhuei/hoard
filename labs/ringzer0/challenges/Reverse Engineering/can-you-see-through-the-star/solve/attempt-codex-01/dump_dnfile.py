#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, "solve/attempt-codex-01/pylib")
import dnfile


def s(x):
    try:
        return str(x)
    except Exception:
        return repr(x)


def main():
    exe = Path(sys.argv[1])
    dn = dnfile.dnPE(str(exe))
    print("[types]")
    for i, row in enumerate(dn.net.mdtables.TypeDef or [], 1):
        print(i, s(row.TypeNamespace), s(row.TypeName), "extends", row.Extends)
    print("[methods]")
    for i, row in enumerate(dn.net.mdtables.MethodDef or [], 1):
        rva = int(row.Rva) if row.Rva is not None else 0
        print(f"{i:04d} token=0x060000{i:02x} rva=0x{rva:x} flags={row.Flags} impl={row.ImplFlags} name={s(row.Name)} sig={row.Signature}")
    print("[fields]")
    for i, row in enumerate(dn.net.mdtables.Field or [], 1):
        print(f"{i:04d} token=0x040000{i:02x} flags={row.Flags} name={s(row.Name)} sig={row.Signature}")
    print("[memberrefs interesting]")
    for i, row in enumerate(dn.net.mdtables.MemberRef or [], 1):
        name = s(row.Name)
        if any(k.lower() in name.lower() for k in ["text", "button", "masked", "append", "concat", "ctor", "click", "char", "string"]):
            print(f"{i:04d} token=0x0a0000{i:02x} class={row.Class} name={name} sig={row.Signature}")
    print("[userstrings]")
    for offs, val in dn.net.user_strings.items():
        print(f"0x{offs:x}: {val!r}")


if __name__ == "__main__":
    main()
