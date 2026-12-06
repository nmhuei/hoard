#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import http.client
import importlib.util
import json
import re
import subprocess


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "session_sid_entropy_probe"
PORT = 18136
NAME = "whcms-codex08-sid-entropy"


def load_harness():
    spec = importlib.util.spec_from_file_location("login_harness", ATTEMPT / "login_body_shape_probe.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load login harness")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.OUT = OUT
    mod.RUNTIME = OUT / "runtime"
    mod.PORT = PORT
    mod.NAME = NAME
    return mod


def raw_request(path: str, cookie: str = ""):
    conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=3)
    headers = {}
    if cookie:
        headers["Cookie"] = cookie
    conn.request("GET", path, headers=headers)
    resp = conn.getresponse()
    data = resp.read()
    out = {
        "status": resp.status,
        "headers": {k.lower(): v for k, v in resp.getheaders()},
        "body_prefix": data[:300].decode("utf-8", "replace"),
    }
    conn.close()
    return out


def extract_sid(set_cookie: str) -> str:
    m = re.search(r"(?:^|;\s*)sid=([^;]+)", set_cookie)
    return m.group(1) if m else ""


def sid_stats(sids: list[str]):
    joined = "".join(sids)
    hex_chars = "0123456789abcdef"
    freqs = {c: joined.count(c) for c in hex_chars}
    sequential_neighbors = sum(1 for a, b in zip(sids, sids[1:]) if int(b, 16) == int(a, 16) + 1)
    return {
        "count": len(sids),
        "unique": len(set(sids)),
        "lengths": sorted(set(map(len, sids))),
        "hex_only": all(re.fullmatch(r"[0-9a-f]+", sid) for sid in sids),
        "duplicate_count": len(sids) - len(set(sids)),
        "sequential_neighbor_count": sequential_neighbors,
        "first_8": sids[:8],
        "hex_freqs": freqs,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    h = load_harness()
    h.copy_runtime()
    proc = None
    try:
        proc = h.start_stack()
        sids = []
        rows = []
        for i in range(160):
            resp = raw_request("/login?username=reader&password=readerpw")
            sid = extract_sid(resp["headers"].get("set-cookie", ""))
            sids.append(sid)
            rows.append({"i": i, "status": resp["status"], "sid": sid, "location": resp["headers"].get("location", "")})

        fixation = []
        for chosen in [
            "fixedsid",
            "0" * 48,
            "a" * 48,
            "__proto__",
            "constructor",
        ]:
            resp = raw_request("/login?username=reader&password=readerpw", f"sid={chosen}")
            new_sid = extract_sid(resp["headers"].get("set-cookie", ""))
            dash_chosen = raw_request("/dashboard", f"sid={chosen}")
            dash_new = raw_request("/dashboard", f"sid={new_sid}") if new_sid else {"status": None, "body_prefix": ""}
            fixation.append(
                {
                    "chosen": chosen,
                    "login_status": resp["status"],
                    "set_sid": new_sid,
                    "reused_chosen": new_sid == chosen,
                    "chosen_dashboard_status": dash_chosen["status"],
                    "new_dashboard_status": dash_new["status"],
                    "new_dashboard_has_reader": "reader" in dash_new.get("body_prefix", ""),
                }
            )

        summary = {
            "sid_stats": sid_stats([sid for sid in sids if sid]),
            "empty_sid_count": sum(1 for sid in sids if not sid),
            "fixation_reused": [r["chosen"] for r in fixation if r["reused_chosen"]],
            "fixation_chosen_valid": [r["chosen"] for r in fixation if r["chosen_dashboard_status"] == 200],
        }
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (OUT / "rows.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
        (OUT / "fixation.json").write_text(json.dumps(fixation, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
    finally:
        subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if proc and proc.poll() is None:
            proc.kill()


if __name__ == "__main__":
    main()
