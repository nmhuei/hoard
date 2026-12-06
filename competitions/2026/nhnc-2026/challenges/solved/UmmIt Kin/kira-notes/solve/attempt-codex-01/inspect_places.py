#!/usr/bin/env python3
import sqlite3
import re
from pathlib import Path

db_path = Path(__file__).resolve().parents[2] / "handout" / "places.sqlite"
con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
con.row_factory = sqlite3.Row

print(f"DB={db_path}")
tables = [r[0] for r in con.execute("select name from sqlite_master where type='table' order by name")]
print("TABLES")
for table in tables:
    print(f"- {table}")

print("\nSCHEMA")
for table in tables:
    cols = con.execute(f'pragma table_info("{table}")').fetchall()
    print(f"[{table}] " + ", ".join(f"{c['name']}:{c['type']}" for c in cols))

needle = re.compile(r"NHNC\{[^}]*\}|flag|kira|note|death|category|ctf|nhnc", re.I)
print("\nTEXT_MATCHES")
for table in tables:
    cols = con.execute(f'pragma table_info("{table}")').fetchall()
    text_cols = [c["name"] for c in cols if any(t in (c["type"] or "").upper() for t in ("CHAR", "CLOB", "TEXT", "VARCHAR"))]
    if not text_cols:
        continue
    names = ", ".join(f'"{c}"' for c in text_cols)
    try:
        for row in con.execute(f'select rowid as __rid, {names} from "{table}"'):
            values = []
            hit = False
            for col in text_cols:
                val = row[col]
                if val is not None:
                    sval = str(val)
                    if needle.search(sval):
                        hit = True
                    values.append(f"{col}={sval[:500]}")
            if hit:
                print(f"[{table}] rowid={row['__rid']} " + " | ".join(values))
    except sqlite3.DatabaseError as exc:
        print(f"[{table}] ERROR {exc}")

print("\nPLACES_RECENT")
if "moz_places" in tables:
    cols = "id,url,title,rev_host,visit_count,hidden,typed,description,preview_image_url"
    for row in con.execute(f"select {cols} from moz_places order by id"):
        vals = dict(row)
        if any(vals.get(k) for k in ("url", "title", "description", "preview_image_url")):
            print(vals)

print("\nBOOKMARKS")
if "moz_bookmarks" in tables:
    q = """
    select b.id,b.type,b.fk,b.parent,b.position,b.title,p.url
    from moz_bookmarks b left join moz_places p on b.fk=p.id
    order by b.id
    """
    for row in con.execute(q):
        print(dict(row))

print("\nALL_STRINGS_WITH_CONTEXT")
blob = db_path.read_bytes()
for m in re.finditer(rb"[\x20-\x7e]{4,}", blob):
    s = m.group().decode("ascii", errors="replace")
    if re.search(r"NHNC|flag|kira|note|death|category|ctf|http|youtu|paste|github|discord", s, re.I):
        print(f"{m.start():08x}: {s[:1000]}")
