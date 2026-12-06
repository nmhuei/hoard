#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import json
import re
import sqlite3


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "saved_init_artifact_correlation"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_text(path: Path) -> str:
    try:
        return path.read_text(errors="replace").strip()
    except OSError:
        return ""


def users_from_db(path: Path):
    try:
        conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        rows = conn.execute("select username, role, password_hash from users order by username").fetchall()
        conn.close()
        return [{"username": u, "role": r, "password_hash": h} for u, r, h in rows]
    except Exception as exc:
        return {"error": repr(exc)}


def root_from_secret(secret: Path) -> Path:
    # Most saved layouts are <root>/run/signer_secret.
    return secret.parent.parent


def classify_root(root: Path) -> str:
    s = str(root)
    if "docker_init_samples" in s or "docker_runtime_samples" in s or "hooked_init_trace" in s:
        return "independent_init_sample"
    if "attempt-codex-08" in s:
        return "attempt08_copied_runtime"
    return "prior_runtime_or_probe"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    secret_paths = sorted(CHAL.glob("solve/**/run/signer_secret"))
    rows = []
    for secret_path in secret_paths:
        root = root_from_secret(secret_path)
        db_path = root / "data" / "whcms.sqlite"
        private_path = root / "run" / "uov_private.json"
        public_path = root / "config" / "uov_public.bin"
        secret = read_text(secret_path)
        row = {
            "root": str(root.relative_to(CHAL)),
            "class": classify_root(root),
            "signer_secret": secret,
            "signer_secret_len": len(secret),
            "signer_secret_hex64": bool(re.fullmatch(r"[0-9a-f]{64}", secret)),
            "signer_secret_sha256": hashlib.sha256(secret.encode()).hexdigest() if secret else "",
            "private_key_sha256": sha256_file(private_path) if private_path.exists() else "",
            "public_key_sha256": sha256_file(public_path) if public_path.exists() else "",
            "db_users": users_from_db(db_path) if db_path.exists() else None,
        }
        if isinstance(row["db_users"], list):
            row["user_hash_fingerprint"] = hashlib.sha256(
                json.dumps(row["db_users"], sort_keys=True).encode()
            ).hexdigest()
        else:
            row["user_hash_fingerprint"] = ""
        rows.append(row)

    independent = [r for r in rows if r["class"] == "independent_init_sample"]
    summary = {
        "artifact_count": len(rows),
        "independent_sample_count": len(independent),
        "secret_unique_total": len({r["signer_secret"] for r in rows if r["signer_secret"]}),
        "secret_unique_independent": len({r["signer_secret"] for r in independent if r["signer_secret"]}),
        "private_key_unique_independent": len({r["private_key_sha256"] for r in independent if r["private_key_sha256"]}),
        "public_key_unique_independent": len({r["public_key_sha256"] for r in independent if r["public_key_sha256"]}),
        "db_user_hash_unique_independent": len({r["user_hash_fingerprint"] for r in independent if r["user_hash_fingerprint"]}),
        "all_secrets_hex64": all(r["signer_secret_hex64"] for r in rows if r["signer_secret"]),
        "secret_duplicate_groups": {
            secret_hash: count
            for secret_hash, count in Counter(r["signer_secret_sha256"] for r in rows if r["signer_secret"]).items()
            if count > 1
        },
        "independent_roots": [r["root"] for r in independent],
    }
    by_secret = defaultdict(list)
    for r in rows:
        by_secret[r["signer_secret_sha256"]].append(r["root"])
    summary["duplicate_secret_roots"] = {
        h: roots for h, roots in by_secret.items() if h and len(roots) > 1
    }

    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "rows.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
