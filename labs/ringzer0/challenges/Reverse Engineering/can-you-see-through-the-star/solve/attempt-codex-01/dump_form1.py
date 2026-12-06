#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, "solve/attempt-codex-01/pylib")
import dnfile


def name(x):
    return str(x)


def token(table, idx):
    return (table << 24) | idx


def main():
    dn = dnfile.dnPE(sys.argv[1])
    tdefs = list(dn.net.mdtables.TypeDef)
    methods = list(dn.net.mdtables.MethodDef)
    fields = list(dn.net.mdtables.Field)
    form_idx = None
    for i, td in enumerate(tdefs, 1):
        if name(td.TypeName) == "Form1":
            form_idx = i
        if i <= 8 or name(td.TypeName) == "Form1":
            print(f"TD {i:03d} {name(td.TypeNamespace)}.{name(td.TypeName)} fields={len(td.FieldList)} methods={len(td.MethodList)}")
    print("[Form1 members]")
    td = tdefs[form_idx - 1]
    for ref in td.FieldList:
        idx = ref.row_index
        row = ref.row
        print(f"FIELD {idx:03d} token=0x{token(0x04, idx):08x} name={name(row.Name)} sig={row.Signature.value.hex() if hasattr(row.Signature, 'value') else row.Signature}")
    for ref in td.MethodList:
        idx = ref.row_index
        row = ref.row
        rva = int(row.Rva or 0)
        print(f"METHOD {idx:03d} token=0x{token(0x06, idx):08x} rva=0x{rva:x} name={name(row.Name)} sig={row.Signature.value.hex() if hasattr(row.Signature, 'value') else row.Signature}")
    print("[interesting MemberRefs]")
    for i, row in enumerate(dn.net.mdtables.MemberRef, 1):
        n = name(row.Name)
        if any(k in n.lower() for k in ["concat", "text", "click", "password", "char", "control", "add", "set_", "get_"]):
            sig = row.Signature.value.hex() if hasattr(row.Signature, "value") else row.Signature
            print(f"MR {i:03d} token=0x{token(0x0a, i):08x} name={n} sig={sig}")


if __name__ == "__main__":
    main()
