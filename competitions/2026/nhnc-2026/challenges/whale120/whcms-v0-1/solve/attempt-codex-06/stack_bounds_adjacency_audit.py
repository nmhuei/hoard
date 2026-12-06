#!/usr/bin/env python3
import json
from pathlib import Path


ATT = Path(__file__).resolve().parent
OUT = ATT / "stack_bounds_adjacency_audit"


# Offsets are relative to the post-prologue rsp used by radare2's handler dump.
# They come from the saved `static/r2_handler_pdr_0x4150.txt` and helper summaries.
REGIONS = [
    {"name": "auth_flag", "kind": "auth_state", "start": 0x60, "size": 4, "note": "var_60h"},
    {"name": "username_state", "kind": "auth_state", "start": 0x64, "size": 0x20, "note": "var_64h"},
    {"name": "role_state", "kind": "auth_state", "start": 0x84, "size": 0x10, "note": "var_84h"},
    {"name": "process/stat_work", "kind": "work", "start": 0xa0, "size": 0x100, "note": "stat/process scratch"},
    {"name": "role_field_tmp", "kind": "parser_tmp", "start": 0x10140, "size": 0x10, "max_write": 0x10},
    {"name": "exp_field_tmp", "kind": "parser_tmp", "start": 0x10150, "size": 0x10, "max_write": 0x10},
    {"name": "type_field_tmp", "kind": "parser_tmp", "start": 0x10170, "size": 0x20, "max_write": 0x20},
    {"name": "username_field_tmp", "kind": "parser_tmp", "start": 0x10190, "size": 0x20, "max_write": 0x20},
    {"name": "sig_bytes_tmp", "kind": "parser_tmp", "start": 0x101f0, "size": 0x28, "max_write": 0x28},
    {"name": "token_sig_ascii_tmp", "kind": "parser_tmp", "start": 0x10220, "size": 0x80, "max_write": 0x80},
    {"name": "name_field_tmp", "kind": "parser_tmp", "start": 0x102a0, "size": 0x400, "max_write": 0x400},
    {"name": "ws_frame_payload", "kind": "frame", "start": 0x126a0, "size": 0x1001, "max_write": 0x1001},
    {"name": "http_handshake_buf", "kind": "handshake", "start": 0x136b0, "size": 0x2000, "max_write": 0x2000},
    {"name": "handshake_accept_buf", "kind": "handshake", "start": 0x156b0, "size": 0x100, "max_write": 0x100},
    {"name": "stack_canary_saved", "kind": "canary", "start": 0x176b8, "size": 8},
]


def end(r):
    return r["start"] + r["size"]


def main():
    auth = [r for r in REGIONS if r["kind"] == "auth_state"]
    writable = [r for r in REGIONS if r.get("max_write")]
    risks = []
    for w in writable:
        w_end = w["start"] + w["max_write"]
        for a in auth:
            overlap = not (w_end <= a["start"] or w["start"] >= end(a))
            toward_auth = w["start"] > end(a)
            risks.append(
                {
                    "writer": w["name"],
                    "auth_target": a["name"],
                    "writer_range": [hex(w["start"]), hex(w_end)],
                    "auth_range": [hex(a["start"]), hex(end(a))],
                    "overlap": overlap,
                    "distance_to_auth": w["start"] - end(a) if toward_auth else a["start"] - w_end,
                    "writer_is_above_auth": toward_auth,
                }
            )
    ordered = sorted(REGIONS, key=lambda r: r["start"])
    gaps = []
    for prev, cur in zip(ordered, ordered[1:]):
        gaps.append({"from": prev["name"], "to": cur["name"], "gap": cur["start"] - end(prev)})
    report = {
        "regions": ordered,
        "auth_overlap_risks": [r for r in risks if r["overlap"]],
        "closest_writers_to_auth": sorted(risks, key=lambda r: abs(r["distance_to_auth"]))[:12],
        "gaps": gaps,
        "conclusion": "All attacker-sized frame/field buffers sit at much higher rsp offsets than the auth state. Their bounded forward writes cannot reach auth_flag/username/role; overruns would move toward later scratch/canary, not downward into auth slots.",
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    md = [
        "# Stack Bounds Adjacency Audit",
        "",
        f"- auth overlap risks: `{len(report['auth_overlap_risks'])}`",
        f"- conclusion: {report['conclusion']}",
        "",
        "## Ordered Regions",
    ]
    for r in ordered:
        md.append(f"- `{r['name']}` `{r['kind']}` `{hex(r['start'])}..{hex(end(r))}`")
    md.extend(["", "## Closest Writers To Auth"])
    for r in report["closest_writers_to_auth"]:
        md.append(
            f"- `{r['writer']}` -> `{r['auth_target']}` distance `{r['distance_to_auth']}` "
            f"overlap `{r['overlap']}` range `{r['writer_range'][0]}..{r['writer_range'][1]}`"
        )
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print(json.dumps({
        "auth_overlap_risks": len(report["auth_overlap_risks"]),
        "closest": report["closest_writers_to_auth"][:5],
        "conclusion": report["conclusion"],
    }, indent=2))


if __name__ == "__main__":
    main()
