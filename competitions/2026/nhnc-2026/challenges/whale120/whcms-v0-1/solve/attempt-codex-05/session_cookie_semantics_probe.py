#!/usr/bin/env python3
import json
from pathlib import Path
from urllib.parse import urlencode, quote

import live_dashboard_signer_influence as webh


ATT = Path(__file__).resolve().parent
OUT = ATT / "session_cookie_semantics_probe"


def main():
    # Reuse the local web harness but move all mutable globals to this probe's folder/ports.
    webh.OUT = OUT
    webh.RUNTIME = OUT / "runtime"
    webh.NAME = "whcms-codex05-session-cookie"
    webh.WEB_PORT = 18145
    webh.SIGNER_PORT = 19145
    result = {"cases": []}
    webh.reset_runtime()
    signer_log = []
    signer = webh.start_fake_signer(signer_log)
    proc = webh.start_web()
    try:
        if not webh.wait_ready():
            raise RuntimeError("web not ready")
        fixed = "F" * 48
        login_fixed = webh.web_request(
            "GET",
            "/login?" + urlencode({"username": "reader", "password": "readerpw"}),
            headers={"Cookie": f"sid={fixed}"},
        )
        fixed_set = login_fixed["headers"].get("set-cookie", "").split(";", 1)[0]
        login = webh.web_request("GET", "/login?" + urlencode({"username": "reader", "password": "readerpw"}))
        good = login["headers"].get("set-cookie", "").split(";", 1)[0]
        good_value = good.split("=", 1)[1] if "=" in good else good
        result["fixed_login_set_cookie"] = fixed_set
        result["baseline_cookie"] = good
        tests = {
            "exact_good": f"sid={good_value}",
            "duplicate_bad_then_good": f"sid=bad; sid={good_value}",
            "duplicate_good_then_bad": f"sid={good_value}; sid=bad",
            "json_cookie_string_good": "sid=j:" + json.dumps(good_value),
            "json_cookie_array_good": "sid=j:" + json.dumps([good_value]),
            "urlencoded_good": "sid=" + quote(good_value),
            "quoted_good": f'sid="{good_value}"',
            "fixed_old_sid": f"sid={fixed}",
        }
        for label, cookie in tests.items():
            before = len(signer_log)
            resp = webh.web_request("GET", "/dashboard", headers={"Cookie": cookie})
            result["cases"].append({
                "label": label,
                "cookie": cookie,
                "status": resp["status"],
                "location": resp["headers"].get("location"),
                "body_has_dashboard": "Realtime Token" in resp.get("body_head", "") or "dashboard" in resp.get("body_head", "").lower(),
                "new_signer_calls": signer_log[before:],
            })
    finally:
        webh.subprocess.run(["docker", "rm", "-f", webh.NAME], stdout=webh.subprocess.DEVNULL, stderr=webh.subprocess.DEVNULL)
        if proc.poll() is None:
            proc.kill()
        signer.shutdown()
    result["signer_call_count"] = len(signer_log)
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "fixed_login_reused_attacker_sid": result.get("fixed_login_set_cookie") == f"sid={fixed}",
        "accepted_cases": [
            {
                "label": c["label"],
                "status": c["status"],
                "signer_bodies": [x.get("body_json") for x in c["new_signer_calls"]],
            }
            for c in result["cases"]
            if c["status"] == 200 and c["new_signer_calls"]
        ],
        "redirect_cases": [c["label"] for c in result["cases"] if c["status"] in (301, 302)],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
