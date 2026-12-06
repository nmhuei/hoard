#!/usr/bin/env python3
"""Build a compact first-strike RCE queue from static verifier/loader models.

This is a request-budget optimizer for a fresh live instance. It does not run
pickle payloads. It reuses the parser-model acceptance checks and greedily
selects small, high-signal payloads that cover distinct verify/load bug models.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import parser_model_acceptance_audit as acceptance

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "first-strike-payloads"


def source_family(rec: dict) -> str:
    text = f"{rec.get('source_manifest', '')} {rec.get('selected_file', '')}".lower()
    if "outer-hex" in text:
        return "outer_hex"
    if "inner-unicode" in text:
        return "inner_unicode"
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


def quality_score(rec: dict, body_len: int) -> int:
    text = " ".join(
        str(rec.get(key, ""))
        for key in ("label", "loader_target", "rce_variant", "source_manifest", "selected_file")
    ).lower()
    score = 0
    if "flagonly_" in text:
        score += 180
    if "direct_" in text:
        score += 110
    if "noeval_" in text:
        score += 145
    if "manual_noeval" in text:
        score += 220
    if "subprocess_getoutput" in text or "subprocess_check_output" in text:
        score += 95
    if "os_system" in text:
        score += 70
    if "raise_multi_write" in text:
        score += 170
    elif "raise_output" in text:
        score += 125
    if "multi_write" in text:
        score += 75
    if "p0_" in text:
        score += 80
    if "outer_hex" in text or "outer-hex" in text:
        score += 60
    if "inner_unicode" in text or "inner-unicode" in text:
        score += 55
    if "digest" in text:
        score += 45
    if "last_b64_segment" in text or "first_b64_segment" in text:
        score += 35
    digest_len = rec.get("digest_len")
    if digest_len in {0, 1, 2, 63, 65}:
        score += 70
    if body_len <= 2500:
        score += 80
    elif body_len <= 4000:
        score += 55
    elif body_len <= 7000:
        score += 25
    else:
        score -= min(160, body_len // 200)
    return score


def accepted_models(rec: dict, body: bytes) -> set[str]:
    models: set[str] = set()
    for name, fn in acceptance.MODELS.items():
        raw = fn(body)
        if acceptance.attacker_raw(raw):
            models.add(name)
    for name, fn in acceptance.REC_MODELS.items():
        raw = fn(rec, body)
        if acceptance.attacker_raw(raw):
            models.add(name)
    return models


def features_for(rec: dict, models: set[str]) -> set[str]:
    features = {f"model:{model}" for model in models}
    family = source_family(rec)
    features.add(f"family:{family}")
    text = " ".join(
        str(rec.get(key, ""))
        for key in ("label", "loader_target", "rce_variant", "source_manifest", "selected_file")
    ).lower()
    for needle, feature in [
        ("flagonly_", "style:flagonly"),
        ("direct_", "style:direct"),
        ("noeval_", "style:noeval"),
        ("manual_noeval", "style:manual_noeval"),
        ("subprocess_getoutput", "style:subprocess_getoutput"),
        ("subprocess_check_output", "style:subprocess_check_output"),
        ("os_system", "style:os_system"),
        ("raise_multi_write", "style:raise_multi_write"),
        ("raise_output", "style:raise_output"),
        ("multi_write", "style:multi_write"),
        ("p0_", "style:protocol0"),
        ("p2_", "style:protocol2"),
        ("utf8_bom", "separator:utf8_bom"),
        ("nul", "separator:nul"),
        ("nbsp", "separator:nbsp"),
    ]:
        if needle in text:
            features.add(feature)
    digest_len = rec.get("digest_len")
    if isinstance(digest_len, int):
        features.add(f"digest_len:{digest_len}")
    for pair in rec.get("coverage_model_pairs", [])[:80]:
        if isinstance(pair, str):
            features.add(f"pair:{pair}")
    return features


def selection_gain(rec: dict, uncovered: set[str], selected_count: int) -> int:
    features = set(rec["first_strike_features"])
    new = features & uncovered
    model_new = {feat for feat in new if feat.startswith("model:")}
    family_new = {feat for feat in new if feat.startswith("family:")}
    pair_new = {feat for feat in new if feat.startswith("pair:")}
    style_new = new - model_new - family_new - pair_new
    gain = 0
    gain += 1200 * len(model_new)
    gain += 220 * len(family_new)
    gain += min(700, 18 * len(pair_new))
    gain += 75 * len(style_new)
    gain += int(rec["first_strike_quality"])
    if selected_count < 12:
        gain += 80
    gain -= int(rec.get("body_len", 999999)) // 160
    return gain


def rec_text(rec: dict) -> str:
    return " ".join(
        str(rec.get(key, ""))
        for key in ("label", "loader_target", "rce_variant", "source_manifest", "selected_file")
    ).lower()


def best_for(remaining: list[dict], predicate) -> dict | None:
    matches = [rec for rec in remaining if predicate(rec)]
    if not matches:
        return None
    return sorted(
        matches,
        key=lambda rec: (
            -int(rec.get("first_strike_quality", 0)),
            int(rec.get("body_len", 999999)),
            str(rec.get("selected_file", "")),
        ),
    )[0]


def main() -> int:
    rows = acceptance.load_rows()
    candidates: dict[str, dict] = {}
    for rec in rows:
        body = acceptance.body_for(rec)
        if body is None:
            continue
        models = accepted_models(rec, body)
        if not models:
            continue
        body_sha = rec.get("body_sha256") or hashlib.sha256(body).hexdigest()
        body_len = int(rec.get("body_len", len(body)))
        rec = dict(rec)
        rec["body_sha256"] = body_sha
        rec["body_len"] = body_len
        rec["first_strike_models"] = sorted(models)
        rec["first_strike_features"] = sorted(features_for(rec, models))
        rec["first_strike_quality"] = quality_score(rec, body_len)
        old = candidates.get(body_sha)
        if old is None:
            candidates[body_sha] = rec
            continue
        old_key = (len(old["first_strike_models"]), old["first_strike_quality"], -int(old.get("body_len", 999999)))
        new_key = (len(rec["first_strike_models"]), rec["first_strike_quality"], -body_len)
        if new_key > old_key:
            candidates[body_sha] = rec

    all_features: set[str] = set()
    for rec in candidates.values():
        all_features.update(rec["first_strike_features"])
    required = {feat for feat in all_features if feat.startswith(("model:", "family:", "style:", "digest_len:"))}
    uncovered = set(required)

    remaining = list(candidates.values())
    selected: list[dict] = []
    max_count = 48
    min_count = 36

    forced_specs = [
        (
            "inner-response-subprocess",
            lambda rec: source_family(rec) == "inner_unicode"
            and "inner_separator_first_verifies_last_loads" in rec["first_strike_models"]
            and "subprocess_getoutput" in rec_text(rec),
        ),
        (
            "b64-response-subprocess",
            lambda rec: source_family(rec) == "b64_segment"
            and "b64_first_segment_verifies_last_loads" in rec["first_strike_models"]
            and "subprocess_getoutput" in rec_text(rec),
        ),
        (
            "digest-response-subprocess",
            lambda rec: source_family(rec) == "digest_truncation"
            and "digest_metadata_non64_skip_loads" in rec["first_strike_models"]
            and "subprocess_getoutput" in rec_text(rec),
        ),
    ]
    for tag, predicate in forced_specs:
        rec = best_for(remaining, predicate)
        if rec is None:
            continue
        rec = dict(rec)
        rec["first_strike_forced"] = tag
        selected.append(rec)
        uncovered -= set(rec["first_strike_features"])
        remaining = [item for item in remaining if item["body_sha256"] != rec["body_sha256"]]

    while remaining and len(selected) < max_count:
        ranked = sorted(
            remaining,
            key=lambda rec: (
                -selection_gain(rec, uncovered, len(selected)),
                int(rec.get("body_len", 999999)),
                str(rec.get("selected_file", "")),
            ),
        )
        best = ranked[0]
        gain = selection_gain(best, uncovered, len(selected))
        if gain <= 0 and len(selected) >= min_count:
            break
        selected.append(best)
        uncovered -= set(best["first_strike_features"])
        remaining = [rec for rec in remaining if rec["body_sha256"] != best["body_sha256"]]

    for idx, rec in enumerate(selected, 1):
        rec["first_strike_rank"] = idx

    model_counts = {name: 0 for name in list(acceptance.MODELS) + list(acceptance.REC_MODELS)}
    family_counts: dict[str, int] = {}
    for rec in selected:
        for model in rec["first_strike_models"]:
            model_counts[model] = model_counts.get(model, 0) + 1
        family = source_family(rec)
        family_counts[family] = family_counts.get(family, 0) + 1

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "candidate_count": len(candidates),
        "selected_count": len(selected),
        "uncovered_required_features": sorted(uncovered),
        "model_counts": model_counts,
        "family_counts": family_counts,
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# first_strike_queue",
        "",
        f"candidate_count: {len(candidates)}",
        f"selected_count: {len(selected)}",
        f"uncovered_required_features: {len(uncovered)}",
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
            f"- rank={rec['first_strike_rank']} models={','.join(rec['first_strike_models'])} "
            f"family={source_family(rec)} len={rec['body_len']} variant=`{rec.get('rce_variant', '')}` "
            f"file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if selected and not uncovered.intersection({f"model:{name}" for name in model_counts}) else 1


if __name__ == "__main__":
    raise SystemExit(main())
