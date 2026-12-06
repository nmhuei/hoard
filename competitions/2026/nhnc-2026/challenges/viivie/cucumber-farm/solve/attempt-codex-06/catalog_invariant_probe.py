#!/usr/bin/env python3
import base64
import binascii
import json
import math
import os
import re
import time
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "catalog-invariant-probe" / time.strftime("%Y%m%d-%H%M%S")
CATALOG = ROOT / "handout" / "captured-live" / "api_state.json"


FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")
TOKEN_RE = re.compile(r"[A-Za-z0-9_+\-/=]{8,}")
HEX_RE = re.compile(r"\b[0-9a-fA-F]{8,}\b")
ZERO_WIDTH = {
    "\u200b", "\u200c", "\u200d", "\u2060", "\ufeff",
    "\u180e", "\u200e", "\u200f", "\u202a", "\u202b", "\u202c",
    "\u202d", "\u202e",
}


def walk(obj, path="$"):
    yield path, obj
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


def strings(obj):
    for path, value in walk(obj):
        if isinstance(value, str):
            yield path, value


def decode_candidates(text):
    out = []
    compact = re.sub(r"\s+", "", text)
    for token in TOKEN_RE.findall(compact):
        if len(token) < 12:
            continue
        for alt in (token, token.replace("-", "+").replace("_", "/")):
            pad = "=" * ((4 - len(alt) % 4) % 4)
            try:
                raw = base64.b64decode(alt + pad, validate=False)
            except (binascii.Error, ValueError):
                continue
            if raw and sum(32 <= b < 127 or b in (9, 10, 13) for b in raw) / len(raw) > 0.75:
                try:
                    out.append({"kind": "base64", "token": token, "decoded": raw.decode("utf-8", "replace")[:300]})
                except Exception:
                    pass
    for token in HEX_RE.findall(compact):
        if len(token) % 2:
            continue
        try:
            raw = bytes.fromhex(token)
        except ValueError:
            continue
        if raw and sum(32 <= b < 127 or b in (9, 10, 13) for b in raw) / len(raw) > 0.75:
            out.append({"kind": "hex", "token": token, "decoded": raw.decode("utf-8", "replace")[:300]})
    return out


def numeric_issues(path, value):
    issues = []
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return issues
    if not math.isfinite(float(value)):
        issues.append({"path": path, "issue": "non_finite", "value": repr(value)})
    if "cost" in path.lower() and value <= 0:
        issues.append({"path": path, "issue": "non_positive_cost", "value": value})
    if ("scale" in path.lower() or "multiplier" in path.lower()) and value < 0:
        issues.append({"path": path, "issue": "negative_scale_or_multiplier", "value": value})
    if "weight" in path.lower() and value < 0:
        issues.append({"path": path, "issue": "negative_weight", "value": value})
    if abs(float(value)) >= 1e18:
        issues.append({"path": path, "issue": "huge_number", "value": value})
    return issues


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    raw = CATALOG.read_text(encoding="utf-8")

    ids = {}
    duplicate_ids = []
    nfkc_collisions = {}
    unicode_anomalies = []
    flags = FLAG_RE.findall(raw)
    decodes = []
    issues = []

    for path, value in walk(data):
        issues.extend(numeric_issues(path, value))

    for path, value in strings(data):
        flags.extend(FLAG_RE.findall(value))
        if any(ch in value for ch in ZERO_WIDTH):
            unicode_anomalies.append({"path": path, "issue": "zero_width", "repr": repr(value)})
        if value != unicodedata.normalize("NFKC", value):
            unicode_anomalies.append({
                "path": path,
                "issue": "nfkc_changes",
                "value": value,
                "nfkc": unicodedata.normalize("NFKC", value),
            })
        if any(unicodedata.bidirectional(ch) in {"RLO", "LRO", "RLE", "LRE", "PDF", "BN"} for ch in value):
            unicode_anomalies.append({"path": path, "issue": "bidi_control", "repr": repr(value)})
        decodes.extend({"path": path, **d} for d in decode_candidates(value))

    object_lists = ["upgrades", "badges", "consumables", "achievements"]
    for list_name in object_lists:
        for item in data.get(list_name, []):
            item_id = item.get("id")
            if item_id is None:
                continue
            if item_id in ids:
                duplicate_ids.append({"id": item_id, "first": ids[item_id], "second": f"{list_name}"})
            ids[item_id] = list_name
            key = unicodedata.normalize("NFKC", item_id).casefold()
            nfkc_collisions.setdefault(key, []).append({"id": item_id, "list": list_name})

    collisions = {k: v for k, v in nfkc_collisions.items() if len(v) > 1}

    upgrade_ids = {u.get("id") for u in data.get("upgrades", [])}
    badge_ids = {b.get("id") for b in data.get("badges", [])}
    consumable_ids = {c.get("id") for c in data.get("consumables", [])}
    event_ids = {e.get("id") for e in data.get("eventControl", {}).get("events", [])}

    ref_issues = []
    for u in data.get("upgrades", []):
        rb = u.get("requiredBadge")
        if rb and rb not in badge_ids:
            ref_issues.append({"kind": "unknown_requiredBadge", "upgrade": u.get("id"), "requiredBadge": rb})
    for b in data.get("badges", []):
        tu = b.get("targetUpgrade")
        if tu and tu not in upgrade_ids:
            ref_issues.append({"kind": "unknown_targetUpgrade", "badge": b.get("id"), "targetUpgrade": tu})
    for a in data.get("achievements", []):
        crit = a.get("criteria", {})
        if isinstance(crit, dict):
            for key in ("upgrade", "badge", "consumable", "event"):
                ref = crit.get(key)
                if not ref:
                    continue
                allowed = {"upgrade": upgrade_ids, "badge": badge_ids, "consumable": consumable_ids, "event": event_ids}[key]
                if ref not in allowed:
                    ref_issues.append({"kind": f"unknown_achievement_{key}", "achievement": a.get("id"), key: ref})

    flag_item = next((c for c in data.get("consumables", []) if c.get("id") == "flag-cucumber"), None)
    flag_item_dump = flag_item.copy() if flag_item else None

    # Rank outliers by cost-to-benefit for schema mistakes, not as an economy grind.
    upgrade_outliers = []
    for u in data.get("upgrades", []):
        benefit = float(u.get("perClick", 0) or 0) + 20.0 * float(u.get("cps", 0) or 0)
        cost = float(u.get("baseCost", u.get("cost", 0)) or 0)
        if benefit:
            upgrade_outliers.append({
                "id": u.get("id"),
                "cost": cost,
                "scale": u.get("scale"),
                "perClick": u.get("perClick"),
                "cps": u.get("cps"),
                "benefit20s": benefit,
                "cost_per_benefit20s": cost / benefit,
            })
    upgrade_outliers.sort(key=lambda row: row["cost_per_benefit20s"])

    event_shapes = []
    for e in data.get("eventControl", {}).get("events", []):
        event_shapes.append({
            "id": e.get("id"),
            "weight": e.get("weight"),
            "duration": e.get("duration"),
            "fields": sorted(e.keys()),
            "negative_fields": {k: v for k, v in e.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v < 0},
            "huge_fields": {k: v for k, v in e.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) >= 1e6},
        })

    summary = {
        "catalog": str(CATALOG),
        "flags": sorted(set(flags)),
        "counts": {
            "upgrades": len(data.get("upgrades", [])),
            "badges": len(data.get("badges", [])),
            "consumables": len(data.get("consumables", [])),
            "achievements": len(data.get("achievements", [])),
            "events": len(data.get("eventControl", {}).get("events", [])),
        },
        "duplicate_ids": duplicate_ids,
        "nfkc_id_collisions": collisions,
        "unicode_anomalies": unicode_anomalies[:200],
        "numeric_issues": issues[:200],
        "reference_issues": ref_issues,
        "flag_item": flag_item_dump,
        "upgrade_best_static_ratios": upgrade_outliers[:12],
        "event_shapes": event_shapes,
        "decoded_text_candidates": decodes[:100],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "flag_count": len(summary["flags"]),
        "issue_count": len(duplicate_ids) + len(collisions) + len(unicode_anomalies) + len(issues) + len(ref_issues),
        "decode_count": len(decodes),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
