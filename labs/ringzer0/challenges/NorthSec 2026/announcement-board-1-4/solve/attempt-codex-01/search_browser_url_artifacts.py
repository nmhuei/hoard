#!/usr/bin/env python3
from pathlib import Path
import os
import re
import shutil
import sqlite3
import tempfile

HOME = Path.home()
profiles = [
    HOME / "Library/Application Support/Google/Chrome/Default/History",
    HOME / "Library/Application Support/Google/Chrome/Profile 1/History",
    HOME / "Library/Application Support/Google/Chrome/Profile 2/History",
]

terms = re.compile(r"(ringzer0|spawn2pwn|challenges/420|announcement|board)", re.I)

def scrub(url: str) -> str:
    url = re.sub(r"([?&][^=]{0,32}=)[^&]+", r"\1<redacted>", url)
    return url

for db in profiles:
    if not db.exists():
        continue
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        shutil.copy2(db, tmp_path)
        con = sqlite3.connect(tmp_path)
        cur = con.execute(
            "select url, title, datetime(last_visit_time/1000000-11644473600,'unixepoch') "
            "from urls order by last_visit_time desc limit 5000"
        )
        print(f"## {db}")
        count = 0
        for url, title, ts in cur:
            text = f"{url} {title or ''}"
            if terms.search(text):
                print(f"{ts}\t{scrub(url)}\t{title or ''}")
                count += 1
        print(f"matches={count}")
        con.close()
    except Exception as e:
        print(f"## {db}\nERROR {e!r}")
    finally:
        try:
            tmp_path.unlink()
        except OSError:
            pass
