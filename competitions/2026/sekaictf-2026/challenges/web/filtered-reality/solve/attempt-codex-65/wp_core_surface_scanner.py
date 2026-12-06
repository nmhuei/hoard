#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path


WRITE_PATTERNS = [
    "update_user_meta",
    "update_user_option",
    "update_option",
    "add_option",
    "set_transient",
    "set_site_transient",
    "wp_insert_post",
    "wp_update_post",
    "wp_insert_comment",
    "wp_update_comment",
    "wp_handle_upload",
    "wp_upload_bits",
    "file_put_contents",
    "fopen",
    "fwrite",
    "stream_socket",
    "wp_remote_",
    "unserialize",
    "maybe_unserialize",
]


def line_no(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def extract_function(text: str, name: str) -> tuple[int, int, str] | None:
    m = re.search(rf"function\s+{re.escape(name)}\s*\([^)]*\)\s*\{{", text)
    if not m:
        return None
    i = m.end() - 1
    depth = 0
    in_s = in_d = esc = False
    for j in range(i, len(text)):
        c = text[j]
        if esc:
            esc = False
            continue
        if c == "\\" and (in_s or in_d):
            esc = True
            continue
        if c == "'" and not in_d:
            in_s = not in_s
            continue
        if c == '"' and not in_s:
            in_d = not in_d
            continue
        if in_s or in_d:
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return (m.start(), j + 1, text[m.start() : j + 1])
    return None


def first_pos(body: str, needles: list[str]) -> int | None:
    positions = [body.find(n) for n in needles if body.find(n) >= 0]
    return min(positions) if positions else None


def literal_args(body: str, fn: str) -> list[str]:
    out = []
    for m in re.finditer(rf"{re.escape(fn)}\s*\((.*?)\)", body, re.S):
        args = " ".join(m.group(1).split())
        out.append(args[:160])
    return out


def parse_admin_ajax(wp: Path) -> list[dict[str, object]]:
    admin_ajax = (wp / "wp-admin/admin-ajax.php").read_text(errors="replace")
    ajax_actions = (wp / "wp-admin/includes/ajax-actions.php").read_text(errors="replace")
    action_names = sorted(set(re.findall(r"'([a-zA-Z0-9_-]+)'", admin_ajax)))
    rows: list[dict[str, object]] = []
    for action in action_names:
        fn = "wp_ajax_" + action.replace("-", "_")
        found = extract_function(ajax_actions, fn)
        if not found:
            continue
        start, _end, body = found
        first_gate = first_pos(body, ["check_ajax_referer", "check_admin_referer", "current_user_can", "auth_redirect"])
        write_hits = [p for p in WRITE_PATTERNS if p in body]
        nonce_args = literal_args(body, "check_ajax_referer") + literal_args(body, "check_admin_referer")
        caps = literal_args(body, "current_user_can")
        nonce_mints = literal_args(body, "wp_create_nonce")
        pre_gate_writes = []
        if first_gate is not None:
            for p in write_hits:
                pos = body.find(p)
                if 0 <= pos < first_gate:
                    pre_gate_writes.append(p)
        rows.append(
            {
                "action": action,
                "function": fn,
                "line": line_no(ajax_actions, start),
                "writes": write_hits,
                "pre_gate_writes": pre_gate_writes,
                "nonce_checks": nonce_args,
                "caps": caps,
                "nonce_mints": nonce_mints,
            }
        )
    return rows


def route_blocks(text: str) -> list[tuple[int, str]]:
    rows = []
    for m in re.finditer(r"register_rest_route\s*\(", text):
        start = m.start()
        depth = 0
        in_s = in_d = esc = False
        for j in range(start, len(text)):
            c = text[j]
            if esc:
                esc = False
                continue
            if c == "\\" and (in_s or in_d):
                esc = True
                continue
            if c == "'" and not in_d:
                in_s = not in_s
                continue
            if c == '"' and not in_s:
                in_d = not in_d
                continue
            if in_s or in_d:
                continue
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    rows.append((start, text[start : j + 1]))
                    break
    return rows


def parse_rest(wp: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for path in sorted((wp / "wp-includes").rglob("*.php")) + sorted((wp / "wp-admin").rglob("*.php")):
        text = path.read_text(errors="replace")
        if "register_rest_route" not in text:
            continue
        for start, block in route_blocks(text):
            write_hits = [p for p in WRITE_PATTERNS if p in block]
            if not write_hits and "permission_callback" not in block:
                continue
            callbacks = re.findall(r"'callback'\s*=>\s*(?:array\s*\([^)]*\)|'[^']+'|\"[^\"]+\")", block)
            permissions = re.findall(r"'permission_callback'\s*=>\s*(?:array\s*\([^)]*\)|'[^']+'|\"[^\"]+\"|__return_true)", block)
            rows.append(
                {
                    "file": str(path.relative_to(wp)),
                    "line": line_no(text, start),
                    "writes": write_hits,
                    "callbacks": [" ".join(c.split())[:180] for c in callbacks[:4]],
                    "permissions": [" ".join(p.split())[:220] for p in permissions[:4]],
                }
            )
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wp", default="/tmp/wp-6.6.2/wordpress")
    args = ap.parse_args()
    wp = Path(args.wp)
    if not (wp / "wp-admin/admin-ajax.php").exists():
        raise SystemExit(f"missing WordPress tree: {wp}")

    print("# Core admin-ajax actions with mutation/network/deserialization indicators")
    ajax = parse_admin_ajax(wp)
    interesting = [r for r in ajax if r["writes"] or r["nonce_mints"]]
    for r in interesting:
        print(f"\n## {r['action']} -> {r['function']}:{r['line']}")
        print(f"writes={','.join(r['writes']) or '-'} pre_gate={','.join(r['pre_gate_writes']) or '-'}")
        if r["caps"]:
            print("caps=" + " | ".join(r["caps"]))
        if r["nonce_checks"]:
            print("nonce_checks=" + " | ".join(r["nonce_checks"]))
        if r["nonce_mints"]:
            print("nonce_mints=" + " | ".join(r["nonce_mints"]))

    print("\n# REST route registration blocks with mutation indicators")
    for r in parse_rest(wp):
        if not r["writes"]:
            continue
        print(f"\n## {r['file']}:{r['line']}")
        print(f"writes={','.join(r['writes'])}")
        if r["permissions"]:
            print("permissions=" + " | ".join(r["permissions"]))
        if r["callbacks"]:
            print("callbacks=" + " | ".join(r["callbacks"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
