#!/usr/bin/env python3
import base64
import hashlib
import hmac
import json
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-03"
SAMPLES = ATTEMPT / "docker_runtime_samples"
REPORT = ATTEMPT / "secret_derivation_report.txt"


LABELS = [
    b"",
    b"whcms",
    b"whcms-v0.1",
    b"whcms-signer",
    b"signer_secret",
    b"SIGNER_SECRET",
    b"whcms-uov-target-v1",
    b"whcms-uov-vinegar-v1",
    b"NHNC",
]


def candidates(instance_id: bytes, public_key: bytes, constants: list[bytes]) -> dict[str, bytes]:
    out = {}
    hex_id = instance_id.hex().encode()
    out["raw_instance_id"] = instance_id
    out["hex_instance_id"] = hex_id
    out["b64url_instance_id"] = base64.urlsafe_b64encode(instance_id).rstrip(b"=")
    for label in LABELS:
        name = label.decode(errors="replace") or "empty"
        out[f"sha256({name}||raw)"] = hashlib.sha256(label + instance_id).hexdigest().encode()
        out[f"sha256(raw||{name})"] = hashlib.sha256(instance_id + label).hexdigest().encode()
        out[f"sha256({name}||hex)"] = hashlib.sha256(label + hex_id).hexdigest().encode()
        out[f"sha256(hex||{name})"] = hashlib.sha256(hex_id + label).hexdigest().encode()
        out[f"hmac({name},raw)"] = hmac.new(label, instance_id, hashlib.sha256).hexdigest().encode()
        out[f"hmac({name},hex)"] = hmac.new(label, hex_id, hashlib.sha256).hexdigest().encode()
    for idx, k in enumerate(constants):
        if not k:
            continue
        out[f"hmac(const{idx},raw)"] = hmac.new(k, instance_id, hashlib.sha256).hexdigest().encode()
        out[f"hmac(const{idx},hex)"] = hmac.new(k, hex_id, hashlib.sha256).hexdigest().encode()
    out["sha256(public_key)"] = hashlib.sha256(public_key).hexdigest().encode()
    out["sha256(public_key||raw)"] = hashlib.sha256(public_key + instance_id).hexdigest().encode()
    return out


def load_constants() -> list[bytes]:
    blobs = []
    for p in [
        ATTEMPT / "deploy_decoded_report.txt",
        ATTEMPT / "deploy_inventory.json",
        ATTEMPT / "work/dist-extract/dist/docker-compose.yml",
        ATTEMPT / "work/dist-extract/dist/Dockerfile",
        ATTEMPT / "work/dist-extract/dist/entrypoint.sh",
    ]:
        if p.exists():
            blobs.append(p.read_bytes())
    constants = set()
    for blob in blobs:
        for token in blob.replace(b"\n", b" ").split():
            token = token.strip(b"'\"`:,;()[]{}")
            if 6 <= len(token) <= 80 and any(c in token.lower() for c in [b"secret", b"whcms", b"nhnc", b"signer"]):
                constants.add(token)
    return sorted(constants)[:100]


def main() -> None:
    constants = load_constants()
    lines = [f"constants_considered={len(constants)}\n"]
    summary = json.loads((SAMPLES / "summary.json").read_text())
    for s in summary:
        run = SAMPLES / s["run"]
        secret = s["signer_secret"]["text_preview"].encode()
        pub = (run / "config/uov_public.bin").read_bytes()
        meta = json.loads((run / "config/uov_meta.json").read_text())
        ids = [bytes.fromhex(meta["instance_id"])]
        ids += [bytes.fromhex(x) for x in s["private_key_32hex_candidates"]]
        # WHUOV10 public key has the instance id at 0x18; also test nearby windows.
        ids += [pub[i : i + 16] for i in range(0, max(0, min(len(pub) - 15, 512)))]
        matches = []
        for idx, instance_id in enumerate(ids):
            for name, cand in candidates(instance_id, pub, constants).items():
                if cand == secret or cand.strip() == secret.strip():
                    matches.append({"instance_index": idx, "instance_id_hex": instance_id.hex(), "derivation": name})
        lines.append(f"## {s['run']}\n")
        lines.append(f"instance_id={meta['instance_id']} secret_ascii={secret.decode()} secret_len={len(secret)}\n")
        lines.append(f"public_offset_0x18={pub[24:40].hex()}\n")
        lines.append(f"matches={json.dumps(matches, sort_keys=True)}\n")
    REPORT.write_text("".join(lines))
    print(REPORT.read_text())


if __name__ == "__main__":
    main()
