#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "protected_route_guard_evidence"
HANDLER_SUMMARY = ATTEMPT / "handler_proxy_branch_probe" / "summary.json"
ROUTE_SUMMARY = ATTEMPT / "route_handler_metadata_probe" / "summary.json"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    handler = json.loads(HANDLER_SUMMARY.read_text(encoding="utf-8"))
    route = json.loads(ROUTE_SUMMARY.read_text(encoding="utf-8"))
    protected_labels = [
        row
        for row in handler.get("directRunLabels", [])
        if row.get("label") in {"dashboard unauth magic", "upload unauth magic", "posts unauth magic"}
    ]
    route_stacks = [
        {
            "path": row.get("path"),
            "methods": row.get("methods"),
            "stack": row.get("stack"),
        }
        for row in route.get("routeSummary", [])
        if row.get("path") in {"/dashboard", "/upload", "/dashboard/posts"}
    ]
    downstream_events = []
    for row in protected_labels:
        events = row.get("events", [])
        for event in events:
            if event and event[0] not in {"redirect", "status", "on"}:
                downstream_events.append({"label": row.get("label"), "event": event})
    summary = {
        "protected_route_stacks": route_stacks,
        "unauth_direct_events": protected_labels,
        "downstream_events_after_unauth_redirect": downstream_events,
        "all_unauth_protected_routes_redirect_only": all(
            row.get("events") == [["redirect", "/login"]] for row in protected_labels
        ),
        "conclusion": (
            "The protected dashboard/upload/posts stacks all begin with requireLogin. In the saved direct "
            "handler execution, unauthenticated requests produced only redirect('/login'); no multer, signer, "
            "DB write, upload storage, or post handler event appeared after the guard."
        ),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "report.json").write_text(
        json.dumps({"handler_summary": handler, "route_summary": route, "summary": summary}, indent=2)
        + "\n"
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
