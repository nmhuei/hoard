#!/usr/bin/env python3
"""confused-component-rev live capture (stdlib only).

Fetches /api/info + the leaked CCVM1 component, builds the Bearer token EXACTLY
per FINAL_HINT_SPEC.md, GETs /admin/flag, and extracts NHNC{...}.

Usage:
    python3 capture_flag.py --base-url http://HOST:PORT
"""
import argparse
import base64
import hashlib
import json
import re
import sys
import urllib.request
import urllib.error

from ccvm1 import find_ccvm1_blob, run_ccvm1

# Paths to try for the leaked component (wasm carrying the CCVM1 blob).
COMPONENT_PATHS = [
    "/assets/manual.css;name=auth;handler=component",
    "/assets/manual.css;handler=component",
    "/component",
    "/auth.wasm",
    "/component.wasm",
]

DECOY = "p4th_1s_n0t_4lw4ys"


def b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def canonical_json(obj) -> bytes:
    return json.dumps(obj, separators=(",", ":"), sort_keys=True).encode()


def http_get(url, headers=None, timeout=15):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def fetch_info(base_url):
    status, body = http_get(base_url.rstrip("/") + "/api/info")
    return json.loads(body)


def fetch_component(base_url):
    base = base_url.rstrip("/")
    last_err = None
    for path in COMPONENT_PATHS:
        url = base + path
        try:
            status, body = http_get(url)
        except urllib.error.HTTPError as e:
            last_err = f"{path} -> HTTP {e.code}"
            continue
        except Exception as e:  # noqa: BLE001
            last_err = f"{path} -> {e}"
            continue
        if b"CCVM1" in body:
            print(f"[+] component fetched from {path} ({len(body)} bytes)")
            return body
        last_err = f"{path} -> {len(body)} bytes, no CCVM1 magic"
    raise RuntimeError(f"could not fetch a CCVM1-bearing component. last: {last_err}")


def build_token(info, constants, bytecode):
    team_id = info["team"]
    server_time = int(info["server_time"])

    nonce = hashlib.sha256(f"{team_id}:{server_time}".encode()).digest()[:16]

    core_payload = {
        "uid": "admin",
        "team": team_id,
        "exp": server_time + 900,
        "nonce": b64u(nonce),
    }
    canonical = canonical_json(core_payload)

    input_material = (
        hashlib.sha256(canonical).digest()
        + nonce
        + hashlib.sha256(nonce + canonical + constants[:16]).digest()
    )
    assert len(input_material) == 80, len(input_material)

    proof = run_ccvm1(bytecode, constants, input_material)
    assert len(proof) == 32, len(proof)

    final_token_payload = {
        "uid": "admin",
        "team": team_id,
        "exp": server_time + 900,
        "nonce": b64u(nonce),
        "proof": b64u(proof),
    }
    token = b64u(canonical_json(final_token_payload))
    return token, proof


def extract_flag(text):
    # Ignore the decoy path fragment.
    cands = [m for m in re.findall(r"NHNC\{[^}]*\}", text) if DECOY not in m]
    return cands[0] if cands else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", required=True, help="http://HOST:PORT")
    args = ap.parse_args()
    base = args.base_url.rstrip("/")

    info = fetch_info(base)
    print(f"[+] /api/info: team={info['team']} server_time={info['server_time']}")

    component = fetch_component(base)
    constants, bytecode = find_ccvm1_blob(component)
    print(f"[+] CCVM1 blob: constants={len(constants)}B bytecode={len(bytecode)}B")

    token, proof = build_token(info, constants, bytecode)
    print(f"[+] proof (b64u): {b64u(proof)}")
    print(f"[+] token ({len(token)} chars): {token}")

    try:
        status, body = http_get(base + "/admin/flag",
                                 headers={"Authorization": f"Bearer {token}"})
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    text = body.decode(errors="replace")
    print(f"[+] /admin/flag -> HTTP {status}")
    print(text)

    flag = extract_flag(text)
    if flag:
        print(f"\n[FLAG] {flag}")
        return 0
    print("\n[!] no NHNC{...} flag found in response", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
