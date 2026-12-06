#!/usr/bin/env python3
import json
import os
import stat
import zipfile
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-03"
ZIP_PATH = ROOT / "handout" / "dist.zip"
OUT = ATTEMPT / "work" / "dist-extract"
SUMMARY = ATTEMPT / "deploy_inventory.json"


def safe_member_path(base: Path, name: str) -> Path:
    target = (base / name).resolve()
    if not str(target).startswith(str(base.resolve()) + os.sep):
        raise ValueError(f"unsafe zip path: {name}")
    return target


def extract_zip() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH) as zf:
        for info in zf.infolist():
            target = safe_member_path(OUT, info.filename)
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, target.open("wb") as dst:
                dst.write(src.read())
            mode = (info.external_attr >> 16) & 0o777
            if mode:
                target.chmod(mode)


def is_probably_text(path: Path) -> bool:
    try:
        data = path.read_bytes()[:8192]
    except OSError:
        return False
    if b"\x00" in data:
        return False
    return True


def classify(path: Path) -> str:
    lower = path.name.lower()
    rel = str(path.relative_to(OUT)).lower()
    mode = path.stat().st_mode
    if lower.startswith("dockerfile") or "dockerfile" in lower:
        return "dockerfile"
    if lower in {"docker-compose.yml", "docker-compose.yaml"} or "compose" in lower:
        return "compose"
    if lower.endswith(".sh") or stat.S_IMODE(mode) & 0o111 and is_probably_text(path):
        return "shell_or_entrypoint"
    if lower.startswith(".env") or lower.endswith(".env"):
        return "env"
    if lower.endswith((".service", ".socket", ".timer")):
        return "systemd"
    if "supervisor" in rel or lower in {"procfile", "process.yml"}:
        return "process_supervisor"
    if lower.endswith((".js", ".mjs", ".cjs", ".json")) and ("start" in rel or "init" in rel or "bootstrap" in rel or "entry" in rel or "src/" in rel):
        return "node_or_config"
    if any(key in rel for key in ("entrypoint", "startup", "start", "bootstrap", "init", "run/")) and is_probably_text(path):
        return "startup_text"
    return ""


def main() -> None:
    extract_zip()
    inventory = []
    for path in sorted(p for p in OUT.rglob("*") if p.is_file()):
        kind = classify(path)
        text = is_probably_text(path)
        hit_terms = []
        if text:
            body = path.read_text(errors="replace")
            for term in [
                "SIGNER_SECRET_PATH",
                "PRIVATE_KEY_PATH",
                "PUBLIC_KEY_PATH",
                "signer_secret",
                "instance_id",
                "randomBytes",
                "openssl rand",
                "sha256",
                "HMAC",
                "process.env",
                "/run/whcms",
            ]:
                if term.lower() in body.lower():
                    hit_terms.append(term)
        if kind or hit_terms:
            inventory.append(
                {
                    "path": str(path.relative_to(OUT)),
                    "kind": kind or "text_hit",
                    "size": path.stat().st_size,
                    "text": text,
                    "terms": hit_terms,
                }
            )
    SUMMARY.write_text(json.dumps(inventory, indent=2, sort_keys=True))
    for item in inventory:
        terms = ",".join(item["terms"])
        print(f"{item['kind']:20} {item['size']:9} {item['path']} {terms}")
    print(f"[+] extracted to {OUT}")
    print(f"[+] wrote {SUMMARY}")


if __name__ == "__main__":
    main()
