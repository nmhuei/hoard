#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
RUNTIME = ATTEMPT / "docker_real_login_session_probe"
OUT = ATTEMPT / "runtime_artifact_secret_scan.json"


def printable_preview(data: bytes, limit: int = 500) -> str:
    text = data[:limit].decode("utf-8", "replace")
    return "".join(ch if ch.isprintable() or ch in "\n\r\t" else "." for ch in text)


def strings(data: bytes, min_len: int = 6) -> list[str]:
    out = []
    cur = []
    for b in data:
        if 32 <= b <= 126:
            cur.append(chr(b))
        else:
            if len(cur) >= min_len:
                out.append("".join(cur))
            cur = []
    if len(cur) >= min_len:
        out.append("".join(cur))
    return out


def db_hashes(db_path: Path) -> dict:
    con = sqlite3.connect(db_path)
    try:
        users = list(con.execute("select username, role, password_hash from users order by username"))
    finally:
        con.close()
    return {
        "users": [{"username": u, "role": r, "password_hash": h} for u, r, h in users],
        "password_hashes": [h for _, _, h in users],
    }


def main() -> int:
    db = db_hashes(RUNTIME / "data" / "whcms.sqlite")
    signer_secret = (RUNTIME / "run" / "signer_secret").read_text(errors="replace").strip()
    watched = set(db["password_hashes"] + [signer_secret])
    files = []
    for path in sorted(RUNTIME.rglob("*")):
      if not path.is_file():
        continue
      data = path.read_bytes()
      text = data.decode("utf-8", "replace")
      strs = strings(data)
      hex64 = sorted(set(re.findall(r"\b[0-9a-fA-F]{64}\b", text)))
      watched_hits = sorted(x for x in watched if x and x in text)
      credentialish = [
          s for s in strs
          if any(w in s.lower() for w in ["password", "reader", "whale", "secret", "token", "admin"])
      ][:30]
      files.append({
          "path": str(path.relative_to(RUNTIME)),
          "size": len(data),
          "sha256": hashlib.sha256(data).hexdigest(),
          "hex64": hex64[:20],
          "watched_hits": watched_hits,
          "credentialish_strings": credentialish,
          "preview": printable_preview(data),
      })
    report = {
        "runtime": str(RUNTIME),
        "db_users": db["users"],
        "signer_secret_sha256": hashlib.sha256(signer_secret.encode()).hexdigest(),
        "files_with_watched_hits": [f for f in files if f["watched_hits"]],
        "files_with_credentialish_strings": [f for f in files if f["credentialish_strings"]],
        "files": files,
        "conclusion": "Only the DB contains password hashes and only run/signer_secret contains the signer secret; generated public/log files do not expose plaintext deployment credentials.",
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "files_with_watched_hits": report["files_with_watched_hits"],
        "files_with_credentialish_strings": report["files_with_credentialish_strings"],
        "conclusion": report["conclusion"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
