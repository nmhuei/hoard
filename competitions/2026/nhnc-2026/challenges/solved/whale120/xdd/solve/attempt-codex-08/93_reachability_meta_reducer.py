#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "93_reachability_meta_reducer.json"
TEXT_OUT = ROOT / "93_reachability_meta_reducer.out"

MAX_NAME_BYTES = 520
MAX_ESCAPED_BYTES = MAX_NAME_BYTES * 6
GLOBAL_WRITE_END = 24 + MAX_ESCAPED_BYTES + 1


def load_json(name: str) -> dict[str, Any]:
    path = ROOT / name
    if not path.exists():
        return {"_missing": name}
    return json.loads(path.read_text())


def add_target(
    targets: list[dict[str, Any]],
    *,
    source: str,
    label: str,
    kind: str,
    delta: int | None,
    observed_end: int | None,
    note: str = "",
) -> None:
    if delta is None:
        return
    row = {
        "source": source,
        "label": label,
        "kind": kind,
        "delta": delta,
        "observed_end": observed_end,
        "observed_gap": None if observed_end is None else delta - observed_end,
        "global_gap": delta - GLOBAL_WRITE_END,
        "behind": delta < 24,
        "observed_reachable": False if observed_end is None else 24 <= delta <= observed_end,
        "globally_possible_by_span_only": 24 <= delta <= GLOBAL_WRITE_END,
        "note": note,
    }
    targets.append(row)


def collect_87(targets: list[dict[str, Any]]) -> None:
    data = load_json("87_raw_nonce_reachability_sweep.json")
    for r in data.get("results", []):
        label = r.get("label", "?")
        observed_end = r.get("write_end")
        for h in r.get("matching", []):
            add_target(
                targets,
                source="87_raw_nonce",
                label=label,
                kind="current_nonce_value",
                delta=h.get("value_delta"),
                observed_end=observed_end,
            )
            add_target(
                targets,
                source="87_raw_nonce",
                label=label,
                kind="current_nonce_block",
                delta=h.get("block_delta"),
                observed_end=observed_end,
            )


def collect_90(targets: list[dict[str, Any]]) -> None:
    data = load_json("90_nonce_zval_reference_reachability.json")
    for r in data.get("results", []):
        label = r.get("label", "?")
        observed_end = None
        if "escaped_len" in r:
            observed_end = int(r["escaped_len"]) + 24
        for h in r.get("matching_hexes", []):
            add_target(
                targets,
                source="90_nonce_zval",
                label=label,
                kind="current_nonce_value",
                delta=h.get("value_delta"),
                observed_end=observed_end,
            )
            add_target(
                targets,
                source="90_nonce_zval",
                label=label,
                kind="current_nonce_block",
                delta=h.get("block_delta"),
                observed_end=observed_end,
            )
        for ref in r.get("matching_refs", []):
            add_target(
                targets,
                source="90_nonce_zval",
                label=label,
                kind="current_nonce_ref",
                delta=ref.get("ref_delta"),
                observed_end=observed_end,
                note=f"ztype={ref.get('ztype')}",
            )


def collect_91(targets: list[dict[str, Any]]) -> None:
    data = load_json("91_return_array_carrier_reachability.json")
    for r in data.get("results", []):
        label = r.get("label", "?")
        observed_end = None
        if "escaped_len" in r:
            observed_end = int(r["escaped_len"]) + 24
        for assoc in r.get("assocs", []):
            add_target(
                targets,
                source="91_frame_array",
                label=label,
                kind=f"frame_arg:{assoc.get('key')}",
                delta=assoc.get("arg_delta"),
                observed_end=observed_end,
                note=f"arg_type={assoc.get('arg_type')}",
            )
            add_target(
                targets,
                source="91_frame_array",
                label=label,
                kind=f"frame_ht:{assoc.get('key')}",
                delta=assoc.get("ht_delta"),
                observed_end=observed_end,
                note=f"arg_type={assoc.get('arg_type')}",
            )


def collect_92(targets: list[dict[str, Any]]) -> None:
    data = load_json("92_process_map_nonce_reference_scan.json")
    for r in data.get("results", []):
        label = r.get("label", "?")
        observed_end = None
        if "escaped_len" in r:
            observed_end = int(r["escaped_len"]) + 24
        for h in r.get("matching_hexes", []):
            add_target(
                targets,
                source="92_process_map",
                label=label,
                kind="current_nonce_value",
                delta=h.get("value_delta"),
                observed_end=observed_end,
                note=h.get("map", ""),
            )
            add_target(
                targets,
                source="92_process_map",
                label=label,
                kind="current_nonce_block",
                delta=h.get("block_delta"),
                observed_end=observed_end,
                note=h.get("map", ""),
            )
        for ref in r.get("matching_refs", []):
            add_target(
                targets,
                source="92_process_map",
                label=label,
                kind="current_nonce_ref",
                delta=ref.get("ref_delta"),
                observed_end=observed_end,
                note=f"{ref.get('map', '')} ztype={ref.get('ztype')}",
            )


def collect_82_transient(targets: list[dict[str, Any]]) -> None:
    data = load_json("82_csp_delta_sweep.json")
    for r in data.get("results", []):
        label = r.get("label", "?")
        observed_end = r.get("write_end")
        for row in r.get("nonce_rows", []) or r.get("rows", []):
            if not isinstance(row, dict):
                continue
            delta = row.get("value_delta", row.get("block_delta"))
            add_target(
                targets,
                source="82_transient_header",
                label=label,
                kind="transient_nonce_concat",
                delta=delta,
                observed_end=observed_end,
                note="not current nonce; PHP later overwrote it",
            )


def main() -> int:
    targets: list[dict[str, Any]] = []
    collect_87(targets)
    collect_90(targets)
    collect_91(targets)
    collect_92(targets)
    collect_82_transient(targets)

    current = [t for t in targets if t["source"] != "82_transient_header"]
    positive_current = [t for t in current if not t["behind"]]
    observed_reachable_current = [t for t in current if t["observed_reachable"]]
    globally_possible_current = [t for t in current if t["globally_possible_by_span_only"]]
    positive_current_sorted = sorted(positive_current, key=lambda t: t["global_gap"])
    behind_sorted = sorted([t for t in current if t["behind"]], key=lambda t: abs(t["delta"] - 24))
    transient_reachable = [t for t in targets if t["source"] == "82_transient_header" and t["observed_reachable"]]

    report = {
        "max_name_bytes": MAX_NAME_BYTES,
        "max_escaped_bytes": MAX_ESCAPED_BYTES,
        "global_write_end_delta": GLOBAL_WRITE_END,
        "target_count": len(targets),
        "current_target_count": len(current),
        "observed_reachable_current_count": len(observed_reachable_current),
        "globally_possible_current_count": len(globally_possible_current),
        "positive_current_count": len(positive_current),
        "closest_positive_current": positive_current_sorted[:40],
        "closest_behind_current": behind_sorted[:20],
        "observed_reachable_current": observed_reachable_current,
        "globally_possible_current": globally_possible_current,
        "transient_reachable_count": len(transient_reachable),
        "transient_reachable": transient_reachable[:40],
    }
    JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True))

    lines = [
        "# reachability meta reducer",
        f"global_write_end_delta={GLOBAL_WRITE_END} max_escaped_bytes={MAX_ESCAPED_BYTES}",
        f"current_target_count={len(current)} positive_current_count={len(positive_current)}",
        f"observed_reachable_current_count={len(observed_reachable_current)} globally_possible_current_count={len(globally_possible_current)}",
        f"transient_reachable_count={len(transient_reachable)}",
        "closest_positive_current=" + json.dumps(
            [
                {
                    "source": t["source"],
                    "label": t["label"],
                    "kind": t["kind"],
                    "delta": t["delta"],
                    "observed_end": t["observed_end"],
                    "observed_gap": t["observed_gap"],
                    "global_gap": t["global_gap"],
                }
                for t in positive_current_sorted[:20]
            ]
        ),
        "closest_behind_current=" + json.dumps(
            [
                {
                    "source": t["source"],
                    "label": t["label"],
                    "kind": t["kind"],
                    "delta": t["delta"],
                    "observed_end": t["observed_end"],
                }
                for t in behind_sorted[:10]
            ]
        ),
    ]
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
