#!/usr/bin/env python3
import base64
import re

from mssql_probe import connect, run_batch, PROC_B64


def xor_chars(s, key):
    out = []
    for i, ch in enumerate(s):
        out.append(chr(ord(ch) ^ ord(key[i % len(key)])))
    return "".join(out)


def main():
    con = connect()
    cur = con.cursor()
    run_batch(cur, "objects", """
select s.name as schema_name, o.name as object_name, o.type_desc
from sys.objects o
join sys.schemas s on s.schema_id = o.schema_id
where o.is_ms_shipped = 0
order by s.name, o.type_desc, o.name
""")
    for table in ["Accounts", "Gibberish", "flags", "YxA9R69MCb"]:
        run_batch(cur, f"sample-{table}", f"select top 10 * from dbo.[{table}]")
    cur.execute("""
select m.definition
from sys.sql_modules m
join sys.objects o on o.object_id = m.object_id
where o.name = %s
""", (PROC_B64,))
    definition = cur.fetchone()[0]
    print("\n=== definition-prefix ===")
    print(definition[:500])
    m = re.search(r"xs:base64Binary\(''([^']+)''\)", definition)
    if not m:
        raise SystemExit("no embedded base64 stage found")
    stage1 = base64.b64decode(m.group(1)).decode("latin1")
    print("\n=== decoded-stage1 ===")
    print(stage1)
    key_match = re.search(r"@jKDLCbAPWbv=([^,;]+)", stage1, re.IGNORECASE)
    hex_match = re.search(r"@Yns8eBcVsEL0PR=0x([0-9a-fA-F]+)", stage1)
    if key_match:
        print("stage1 key expr:", key_match.group(1))
    if hex_match:
        ciphertext = bytes.fromhex(hex_match.group(1)).decode("latin1")
        for key in ["", "test"]:
            pass
        print("ciphertext bytes:", len(ciphertext))
        for maybe_key in [""] + [str(i) for i in range(10)]:
            if maybe_key:
                pt = xor_chars(ciphertext, maybe_key)
                if any(word in pt.lower() for word in ["select", "flag", "where", "print"]):
                    print(f"\n=== xor-with-{maybe_key!r} ===")
                    print(pt)
    con.close()


if __name__ == "__main__":
    main()
