#!/usr/bin/env python3
"""Build an early RCE queue biased toward dict/canonical state return values.

The first-strike queue optimizes for direct output leakage. This companion
queue covers servers that unpickle attacker bytes but then expect a dict-shaped
game state before serializing a response.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import parser_model_acceptance_audit as acceptance

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "state-compatible-payloads"


def latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def family(rec: dict) -> str:
    text = f"{rec.get('source_manifest', '')} {rec.get('selected_file', '')}".lower()
    if "inner-unicode" in text:
        return "inner_unicode"
    if "outer-hex" in text:
        return "outer_hex"
    if "digest-truncation" in text:
        return "digest_truncation"
    if "selected-rce-variant" in text:
        return "b64_segment"
    if "text-outer" in text:
        return "text_outer"
    if "hit-escalation" in text:
        return "hit_escalation"
    if "coverage-guided" in text:
        return "coverage_guided"
    if "priority-live" in text:
        return "priority"
    if "live-superqueue" in text:
        return "superqueue"
    return "other"


def rec_text(rec: dict) -> str:
    return " ".join(
        str(rec.get(key, ""))
        for key in ("label", "loader_target", "rce_variant", "source_manifest", "selected_file")
    ).lower()


def state_compatible(rec: dict) -> bool:
    text = rec_text(rec)
    return any(
        needle in text
        for needle in (
            "subprocess_getoutput_state",
            "canonical_redeemed",
            "canonical_numeric",
            "top_level_eval_dict",
            "top_level_eval_multi_write",
            "noeval_direct_subprocess_getoutput_state",
            "noeval_flagonly_subprocess_getoutput_state",
        )
    )


def accepted_models(rec: dict, body: bytes) -> set[str]:
    out: set[str] = set()
    for name, fn in acceptance.MODELS.items():
        raw = fn(body)
        if acceptance.attacker_raw(raw):
            out.add(name)
    for name, fn in acceptance.REC_MODELS.items():
        raw = fn(rec, body)
        if acceptance.attacker_raw(raw):
            out.add(name)
    return out


def score(rec: dict, models: set[str], body_len: int) -> int:
    text = rec_text(rec)
    s = 250 * len(models)
    if "subprocess_getoutput_state" in text:
        s += 260
    if "canonical_redeemed" in text:
        s += 220
    if "top_level_eval_dict" in text:
        s += 190
    if "top_level_eval_multi_write" in text:
        s += 170
    if "canonical_numeric" in text:
        s += 130
    if "flagonly_" in text:
        s += 90
    if "direct_" in text:
        s += 70
    if "manual_noeval" in text:
        s -= 80
    if "noeval_" in text:
        s += 80
    if "p0_" in text:
        s += 45
    if "inner_unicode" in text or "inner-unicode" in text:
        s += 55
    if "outer_hex" in text or "outer-hex" in text:
        s += 50
    if "digest" in text:
        s += 35
    if body_len < 4000:
        s += 65
    elif body_len < 7500:
        s += 30
    else:
        s -= min(180, body_len // 180)
    return s


def load_candidate_rows() -> list[dict]:
    patterns = [
        "first-strike-payloads/*/manifest.json",
        "live-superqueue-payloads/*/manifest.json",
        "hit-escalation-payloads/*/manifest.json",
        "coverage-guided-queue-payloads/*/manifest.json",
        "priority-live-queue-payloads/*/manifest.json",
        "selected-rce-variant-payloads/*/manifest.json",
        "inner-unicode-boundary-payloads/*/manifest.json",
        "outer-hex-differential-payloads/*/manifest.json",
        "text-outer-normalization-payloads/*/manifest.json",
        "digest-truncation-payloads/*/manifest.json",
    ]
    rows = []
    seen = set()
    for pattern in patterns:
        path = latest(pattern)
        if path is None:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for rec in data.get("selected", []):
            selected_file = rec.get("selected_file")
            if not selected_file or selected_file in seen:
                continue
            seen.add(selected_file)
            item = dict(rec)
            item["source_manifest"] = str(path.relative_to(HERE))
            rows.append(item)
    return rows


def main() -> int:
    candidates: dict[str, dict] = {}
    for rec in load_candidate_rows():
        if not state_compatible(rec):
            continue
        path = HERE / str(rec.get("selected_file", ""))
        if not path.exists():
            continue
        body = path.read_bytes()
        models = accepted_models(rec, body)
        if not models:
            continue
        body_sha = rec.get("body_sha256") or hashlib.sha256(body).hexdigest()
        rec = dict(rec)
        rec["body_sha256"] = body_sha
        rec["body_len"] = int(rec.get("body_len", len(body)))
        rec["state_compatible_models"] = sorted(models)
        rec["state_compatible_family"] = family(rec)
        rec["state_compatible_score"] = score(rec, models, rec["body_len"])
        old = candidates.get(body_sha)
        if old is None or rec["state_compatible_score"] > old["state_compatible_score"]:
            candidates[body_sha] = rec

    selected = []
    covered_models: set[str] = set()
    covered_families: set[str] = set()
    remaining = list(candidates.values())
    while remaining and len(selected) < 48:
        def key(rec: dict):
            new_models = len(set(rec["state_compatible_models"]) - covered_models)
            new_family = 0 if rec["state_compatible_family"] in covered_families else 1
            return (
                new_models,
                new_family,
                rec["state_compatible_score"],
                -int(rec.get("body_len", 999999)),
            )

        remaining.sort(key=key, reverse=True)
        rec = remaining.pop(0)
        selected.append(rec)
        covered_models.update(rec["state_compatible_models"])
        covered_families.add(rec["state_compatible_family"])

    for idx, rec in enumerate(selected, 1):
        rec["state_compatible_rank"] = idx

    model_counts: dict[str, int] = {}
    family_counts: dict[str, int] = {}
    for rec in selected:
        for model in rec["state_compatible_models"]:
            model_counts[model] = model_counts.get(model, 0) + 1
        fam = rec["state_compatible_family"]
        family_counts[fam] = family_counts.get(fam, 0) + 1

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "candidate_count": len(candidates),
        "selected_count": len(selected),
        "model_counts": model_counts,
        "family_counts": family_counts,
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# state_compatible_queue",
        "",
        f"candidate_count: {len(candidates)}",
        f"selected_count: {len(selected)}",
        "",
        "model_counts:",
    ]
    lines.extend(f"- `{name}`: {count}" for name, count in sorted(model_counts.items()))
    lines.append("")
    lines.append("family_counts:")
    lines.extend(f"- `{name}`: {count}" for name, count in sorted(family_counts.items()))
    lines.append("")
    for rec in selected:
        lines.append(
            f"- rank={rec['state_compatible_rank']} models={','.join(rec['state_compatible_models'])} "
            f"family={rec['state_compatible_family']} len={rec['body_len']} "
            f"variant=`{rec.get('rce_variant', '')}` file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
