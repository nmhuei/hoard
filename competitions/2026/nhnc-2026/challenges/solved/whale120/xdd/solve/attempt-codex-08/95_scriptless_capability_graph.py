#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "95_scriptless_capability_graph.json"
TEXT_OUT = ROOT / "95_scriptless_capability_graph.out"


def load_json(name: str) -> dict[str, Any]:
    path = ROOT / name
    if not path.exists():
        return {"_missing": name}
    return json.loads(path.read_text())


def private_request_edges() -> list[dict[str, Any]]:
    edges: list[dict[str, Any]] = []
    for source in ["16_private_declarative_fetch_census.json", "33_private_resource_extended_matrix.json"]:
        data = load_json(source)
        for row in data.get("results", []):
            hits = row.get("hits") or []
            if not hits:
                continue
            label = row.get("label", "?")
            for hit in hits:
                hit_s = str(hit)
                edges.append(
                    {
                        "source": source,
                        "label": label,
                        "hit": hit_s,
                        "mode": (re.search(r"Mode=([^\\s]+)", hit_s) or [None, "unknown"])[1],
                        "dest": (re.search(r"Dest=([^\\s]+)", hit_s) or [None, "unknown"])[1],
                        "origin": (re.search(r"Origin=([^\\s]*)", hit_s) or [None, ""])[1],
                        "body_readable_without_script": False,
                        "automatic": True,
                    }
                )
    return edges


def auto_drop_edges() -> list[dict[str, Any]]:
    data = load_json("18_auto_post_drop_census.json")
    edges = []
    for row in data.get("results", []):
        stored = row.get("stored", "")
        edges.append(
            {
                "source": "18_auto_post_drop_census.json",
                "label": row.get("label", "?"),
                "stored_len": len(stored),
                "stored": stored[:80],
                "automatic_write": bool(stored),
            }
        )
    return edges


def drop_render_edges() -> list[dict[str, Any]]:
    data = load_json("34_drop_render_escape_fuzz.json")
    edges = []
    for row in data.get("results", []):
        direct = row.get("direct", {})
        value = direct.get("value", "") if isinstance(direct, dict) else ""
        edges.append(
            {
                "source": "34_drop_render_escape_fuzz.json",
                "label": row.get("label", "?"),
                "stored_raw_len": len(row.get("payload_b64", "")),
                "renders_unescaped_active": "<script" in value.lower() or "<meta" in value.lower() or "onerror" in value.lower(),
                "value_head": value[:120],
            }
        )
    return edges


def private_contract() -> dict[str, Any]:
    data = load_json("63_private_service_contract_probe.json")
    receipt_gets = []
    write_methods = []
    for row in data.get("results", []):
        label = row.get("label", "?")
        status = row.get("status")
        body_has_receipt = row.get("receipt_in_body")
        req = row.get("request", "")
        method = req.split(" ", 1)[0] if req else "?"
        if status == 200 and body_has_receipt:
            receipt_gets.append(label)
        if method not in {"GET", "OPTIONS"} and status and int(status) < 400:
            write_methods.append(label)
    return {
        "receipt_get_labels": receipt_gets,
        "receipt_get_count": len(receipt_gets),
        "non_get_success_labels": write_methods,
        "cors_allows_app_origin": any("allowed-origin" in x for x in receipt_gets),
        "cache_control_no_store": all(
            "no-store" in (row.get("headers", {}).get("cache-control", ""))
            for row in data.get("results", [])
            if row.get("status") == 200 and row.get("receipt_in_body")
        ),
    }


def derive_paths(
    priv_edges: list[dict[str, Any]],
    post_edges: list[dict[str, Any]],
    render_edges: list[dict[str, Any]],
    contract: dict[str, Any],
) -> list[dict[str, Any]]:
    paths = []
    for priv in priv_edges:
        for post in post_edges:
            viable = (
                priv["automatic"]
                and priv["body_readable_without_script"]
                and post["automatic_write"]
            )
            paths.append(
                {
                    "kind": "private_fetch_to_drop_post",
                    "private_edge": priv["label"],
                    "post_edge": post["label"],
                    "viable": viable,
                    "blocker": []
                    + ([] if priv["body_readable_without_script"] else ["private response body is not scriptlessly readable"])
                    + ([] if post["automatic_write"] else ["no automatic POST/write to drop.php"]),
                }
            )
    for priv in priv_edges:
        paths.append(
            {
                "kind": "private_navigation_self_exfil",
                "private_edge": priv["label"],
                "viable": False,
                "blocker": ["top-level navigation can request receipt but cannot copy response body to an attacker sink"],
            }
        )
    for render in render_edges:
        if render["renders_unescaped_active"]:
            paths.append(
                {
                    "kind": "drop_stored_active_render",
                    "drop_edge": render["label"],
                    "viable": False,
                    "blocker": ["stored drop render would need a prior automatic write; none observed"],
                }
            )
    if contract["cache_control_no_store"]:
        paths.append(
            {
                "kind": "browser_cache_reuse",
                "viable": False,
                "blocker": ["private receipt responses are Cache-Control: no-store in the observed contract"],
            }
        )
    return paths


def main() -> int:
    priv = private_request_edges()
    post = auto_drop_edges()
    render = drop_render_edges()
    contract = private_contract()
    paths = derive_paths(priv, post, render, contract)
    viable = [p for p in paths if p.get("viable")]
    report = {
        "private_request_edges": priv,
        "auto_drop_edges": post,
        "drop_render_edges": render,
        "private_contract": contract,
        "candidate_path_count": len(paths),
        "viable_path_count": len(viable),
        "viable_paths": viable,
        "blocked_paths_sample": paths[:80],
        "summary": {
            "automatic_private_request_labels": sorted({e["label"] for e in priv}),
            "automatic_drop_write_labels": sorted([e["label"] for e in post if e["automatic_write"]]),
            "drop_active_render_labels": sorted([e["label"] for e in render if e["renders_unescaped_active"]]),
        },
    }
    JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# scriptless capability graph",
        "automatic_private_request_labels=" + json.dumps(report["summary"]["automatic_private_request_labels"]),
        "automatic_drop_write_labels=" + json.dumps(report["summary"]["automatic_drop_write_labels"]),
        "drop_active_render_labels=" + json.dumps(report["summary"]["drop_active_render_labels"]),
        f"receipt_get_count={contract['receipt_get_count']} cors_allows_app_origin={contract['cors_allows_app_origin']} cache_control_no_store={contract['cache_control_no_store']}",
        f"candidate_path_count={len(paths)} viable_path_count={len(viable)}",
    ]
    blockers = {}
    for p in paths:
        for b in p.get("blocker", []):
            blockers[b] = blockers.get(b, 0) + 1
    lines.append("blockers=" + json.dumps(blockers, sort_keys=True))
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
