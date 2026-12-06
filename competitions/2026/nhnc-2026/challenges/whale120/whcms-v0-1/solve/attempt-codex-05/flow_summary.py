#!/usr/bin/env python3
import json
from pathlib import Path


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]


def load_json(rel):
    p = CHAL / rel
    if not p.exists():
        return None
    return json.loads(p.read_text(errors="replace"))


def main():
    route = load_json("solve/attempt-codex-04/v8_server_real_deps_harness/report.json")
    token = load_json("solve/attempt-codex-04/v8_token_verify_api_probe/report.json")
    whws = load_json("solve/attempt-codex-03/whws_inner_static/handler_logic_summary.json")
    secret = load_json("solve/attempt-codex-03/hooked_init_trace/hook_compact_analysis.json")

    routes = []
    if route:
        for r in route.get("routes", []):
            routes.append(f"{r.get('method')} {r.get('path')} ({r.get('handlerCount')} handlers)")

    token_records = {}
    if token:
        for rec in token.get("records", []):
            if rec.get("label") in {
                "issued good token",
                "verifyToken(pubPath, good)",
                "parsePayload(good payload)",
                "verifyToken(pubPath, inj)",
                "parsePayload(inj payload)",
            }:
                token_records[rec["label"]] = rec.get("return") if "return" in rec else rec.get("error")

    lines = [
        "# Authorization / Token Flow",
        "",
        "Recovered from already-materialized pkg cached modules and prior direct `whws` analysis.",
        "",
        "## HTTP Session Layer",
        "",
        "- `GET /login` checks a sqlite row selected by exact username and compares SHA-256(password) to `password_hash`.",
        "- `issueSession(user)` creates a 48-hex `sid` from random bytes and stores the copied user in an in-memory map.",
        "- `currentUser` only maps an exact `sid` cookie to that in-memory user; there is no DB-backed or signed-cookie session verifier.",
        "- `/dashboard`, `/upload`, and `/dashboard/posts` all pass through `requireLogin`.",
        "",
        "## Routes",
        "",
    ]
    if routes:
        lines.extend(f"- {x}" for x in routes)
    else:
        lines.append("- route table unavailable in this run; see prior harness report")

    lines.extend([
        "",
        "## Realtime Token Issuance",
        "",
        "- Authenticated `/dashboard` asks the local signer for the server-side session user only.",
        "- The signer endpoint is `POST /sign-token` on loopback with header `x-whcms-internal: <signer_secret>`.",
        "- Body shape is `{\"username\":\"...\",\"role\":\"...\"}`; client query/body/header values on `/dashboard` do not choose this body.",
        "- `signer_secret` provenance is CSPRNG: `whcms-init` writes `crypto.randomBytes(32).toString('hex')` to `/run/whcms/signer_secret`.",
        "",
        "## Token Wire Format",
        "",
        "- `canonicalPayload(username, role, exp)` is `v1|username=<username>|role=<role>|exp=<exp>`.",
        "- Token wire is `base64url(payload).<80 hex signature>`.",
        "- `verifyToken(publicKeyPath, token)` decodes the payload, parses the exact field order, rejects duplicate/injected fields, checks expiry, parses the 40-byte signature, and verifies the UOV signature over the payload bytes.",
        "",
        "## Native whws Authorization",
        "",
        "- Websocket message types found: `auth`, `message`, `process`.",
        "- `auth` requires a realtime token; `process` requires authenticated user `username == \"whale\"`.",
        "- `process` scans existing files under `/app/uploads/<username>` and runs unquoted ffmpeg on `.jpg`/`.png` entries, but it does not write uploaded media bytes itself.",
        "",
        "## Prior Evidence Snippets",
        "",
    ])

    if secret:
        lines.append(f"- signer secret trace: secret_equals_random_return={secret.get('secret_equals_random_return')}, random_arg_counts={secret.get('random_arg_counts')}")
    if whws:
        derived = whws.get("derived", whws)
        lines.append(f"- whws process requires auth: {derived.get('process_requires_authenticated_connection')}; whale gate: {derived.get('process_has_whale_username_gate')}; write path in process region: {derived.get('process_region_has_content_write_path')}")
    for k, v in token_records.items():
        lines.append(f"- {k}: `{json.dumps(v, sort_keys=True)[:500]}`")

    out_md = ATT / "auth_token_flow.md"
    out_json = ATT / "auth_token_flow.json"
    out_md.write_text("\n".join(lines) + "\n")
    out_json.write_text(json.dumps({
        "routes": routes,
        "token_records": token_records,
        "signer_secret_trace": secret,
        "whws_summary": whws,
    }, indent=2, sort_keys=True) + "\n")
    print(out_md)
    print(out_json)


if __name__ == "__main__":
    main()
