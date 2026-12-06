#!/usr/bin/env python3
import hashlib
import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
SAMPLES = ATTEMPT / "docker_runtime_samples"
HOOK = ATTEMPT / "hooked_init_trace" / "hook_compact_analysis.json"
OUT = ATTEMPT / "uov_key_provenance_report.json"
OUT_MD = ATTEMPT / "uov_key_provenance_report.md"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_instance_id(pub: bytes) -> str:
    # Public key header observed/recovered earlier:
    # magic(8), q/u/o/n little-endian words through offset 0x17, raw16 instance id at 0x18.
    return pub[0x18:0x28].hex()


def flatten_ints(obj):
    if isinstance(obj, int):
        yield obj
    elif isinstance(obj, list):
        for x in obj:
            yield from flatten_ints(x)
    elif isinstance(obj, dict):
        for x in obj.values():
            yield from flatten_ints(x)


def main():
    rows = []
    for run_dir in sorted(SAMPLES.glob("run-*")):
        priv_path = run_dir / "run" / "uov_private.json"
        pub_path = run_dir / "config" / "uov_public.bin"
        meta_path = run_dir / "config" / "uov_meta.json"
        if not (priv_path.exists() and pub_path.exists() and meta_path.exists()):
            continue
        priv = json.loads(priv_path.read_text())
        meta = json.loads(meta_path.read_text())
        pub = pub_path.read_bytes()
        central = priv.get("central", [])
        affine = priv.get("affine", {})
        ints = list(flatten_ints({"central": central, "affine": affine}))
        rows.append({
            "run": run_dir.name,
            "instance_meta": meta["instance_id"],
            "instance_private": priv.get("instanceId"),
            "instance_public_offset_0x18": public_instance_id(pub),
            "private_sha256": sha256_file(priv_path),
            "public_sha256": sha256_file(pub_path),
            "private_size": priv_path.stat().st_size,
            "public_size": pub_path.stat().st_size,
            "central_polynomials": len(central),
            "integer_count_private_core": len(ints),
            "integer_sum_mod_251": sum(ints) % 251,
            "first_central_c": central[0].get("c") if central else None,
            "first_central_lin_prefix": central[0].get("lin", [])[:8] if central else [],
            "labels": priv.get("labels"),
        })

    hook = json.loads(HOOK.read_text()) if HOOK.exists() else {}
    hashes = {
        "private_unique": len({r["private_sha256"] for r in rows}) == len(rows),
        "public_unique": len({r["public_sha256"] for r in rows}) == len(rows),
        "instance_unique": len({r["instance_meta"] for r in rows}) == len(rows),
        "private_instance_matches_meta": all(r["instance_private"] == r["instance_meta"] for r in rows),
        "public_instance_matches_meta": all(r["instance_public_offset_0x18"] == r["instance_meta"] for r in rows),
    }
    hook_summary = {
        "random_arg_counts": hook.get("random_arg_counts"),
        "uov_private_write_line": next((w.get("line") for w in hook.get("interesting_writes", []) if "uov_private.json" in w.get("preview", "")), None),
        "public_key_write_line": next((w.get("line") for w in hook.get("interesting_writes", []) if "uov_public.bin" in w.get("preview", "")), None),
        "signer_secret_write_line": next((w.get("line") for w in hook.get("interesting_writes", []) if "signer_secret" in w.get("preview", "")), None),
        "instance_random_matches": hook.get("instance_random_matches"),
        "secret_random_matches": hook.get("secret_random_matches"),
    }
    verdict = {
        "uov_key_is_fixed_across_inits": not hashes["private_unique"],
        "public_key_is_fixed_across_inits": not hashes["public_unique"],
        "instance_id_is_embedded_but_not_a_seed_by_itself": hashes["private_instance_matches_meta"] and hashes["public_instance_matches_meta"],
        "private_key_generation_consumes_random_bytes": bool(hook_summary["random_arg_counts"] and int(hook_summary["random_arg_counts"].get("1", 0)) > 1000),
        "private_key_written_before_signer_secret": (
            hook_summary["uov_private_write_line"] is not None
            and hook_summary["signer_secret_write_line"] is not None
            and hook_summary["uov_private_write_line"] < hook_summary["signer_secret_write_line"]
        ),
    }
    report = {
        "rows": rows,
        "checks": hashes,
        "hook_summary": hook_summary,
        "verdict": verdict,
    }
    OUT.write_text(json.dumps(report, indent=2))

    md = ["# UOV key provenance report", "", "## Verdict"]
    for k, v in verdict.items():
        md.append(f"- `{k}`: `{v}`")
    md += ["", "## Checks"]
    for k, v in hashes.items():
        md.append(f"- `{k}`: `{v}`")
    md += ["", "## Hook summary"]
    for k, v in hook_summary.items():
        md.append(f"- `{k}`: `{v}`")
    md += ["", "## Sample hashes"]
    for r in rows:
        md.append(f"- `{r['run']}` instance `{r['instance_meta']}` private `{r['private_sha256']}` public `{r['public_sha256']}` first_c `{r['first_central_c']}`")
    OUT_MD.write_text("\n".join(md) + "\n")
    print(json.dumps({"out": str(OUT), "verdict": verdict, "checks": hashes}, indent=2))


if __name__ == "__main__":
    main()
