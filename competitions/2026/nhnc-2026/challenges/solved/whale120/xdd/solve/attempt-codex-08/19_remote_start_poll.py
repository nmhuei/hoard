#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import http.cookiejar
import json
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = "https://nhnc-whale.whale-tw.com"
CHALLENGE = "xdd"
CTX = ssl.create_default_context()
COOKIE_JAR = http.cookiejar.CookieJar()
OPENER = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(COOKIE_JAR),
    urllib.request.HTTPSHandler(context=CTX),
)


def api(path: str, method: str = "GET", obj: dict | None = None, timeout: int = 20) -> tuple[int, dict, str]:
    data = None
    headers = {"User-Agent": "codex08-remote-start-poll"}
    if obj is not None:
        data = json.dumps(obj).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with OPENER.open(req, timeout=timeout) as res:
            return res.status, dict(res.headers), res.read(2_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(2_000_000).decode("utf-8", "replace")


def has_leading_zero_bits(digest: bytes, bits: int) -> bool:
    full = bits // 8
    if any(digest[i] != 0 for i in range(full)):
        return False
    rest = bits % 8
    if rest == 0:
        return True
    return (digest[full] >> (8 - rest)) == 0


def solve_pow(token: str, bits: int) -> dict:
    start = time.time()
    nonce = 0
    while True:
        digest = hashlib.sha256(f"{token}:{nonce}".encode()).digest()
        if has_leading_zero_bits(digest, bits):
            return {
                "token": token,
                "nonce": str(nonce),
                "attempts": nonce + 1,
                "seconds": time.time() - start,
                "digest_hex": digest.hex(),
            }
        nonce += 1


def extract_urls(instance: dict) -> dict:
    urls: dict[str, str] = {}
    for key, value in instance.items():
        if isinstance(value, str) and value.startswith(("http://", "https://")):
            urls[key] = value
    for key in ["connections", "ports", "urls", "services"]:
        value = instance.get(key)
        if isinstance(value, list):
            for idx, item in enumerate(value):
                if not isinstance(item, dict):
                    continue
                label = str(item.get("label") or item.get("name") or item.get("port") or f"{key}{idx}")
                for vv in item.values():
                    if isinstance(vv, str) and vv.startswith(("http://", "https://")):
                        urls[label] = vv
    return urls


def start_instance(pow_solution: dict, out: dict) -> None:
    try:
        status, headers, body = api(
            "/api/instances",
            "POST",
            {"challenge": CHALLENGE, "pow": {"token": pow_solution["token"], "nonce": pow_solution["nonce"]}},
            timeout=240,
        )
        out["start_response"] = {"status": status, "body": body[:3000]}
    except Exception as exc:
        out["start_exception"] = {"type": type(exc).__name__, "message": str(exc)}


def list_instances() -> tuple[int, list, str]:
    status, _headers, body = api("/api/instances", timeout=20)
    if status != 200:
        return status, [], body
    try:
        return status, json.loads(body).get("instances", []), body
    except json.JSONDecodeError:
        return status, [], body


def delete_instance(instance_id: str) -> dict:
    status, _headers, body = api("/api/instances/" + urllib.parse.quote(instance_id), "DELETE", timeout=30)
    return {"status": status, "body": body[:2000]}


def main() -> int:
    report: dict = {"challenge": CHALLENGE, "polls": []}
    status, headers, body = api("/api/pow", "POST", {"challenge": CHALLENGE})
    report["pow_response"] = {"status": status, "body": body[:1000], "set_cookie_seen": "Set-Cookie" in headers}
    if status != 200:
        (ROOT / "19_remote_start_poll.json").write_text(json.dumps(report, indent=2, sort_keys=True))
        return 1

    challenge = json.loads(body)
    pow_solution = solve_pow(challenge["token"], int(challenge["difficulty_bits"]))
    report["pow_solution"] = {k: pow_solution[k] for k in ["nonce", "attempts", "seconds", "digest_hex"]}
    report["cookie_count"] = len(COOKIE_JAR)

    start_out: dict = {}
    thread = threading.Thread(target=start_instance, args=(pow_solution, start_out), daemon=True)
    thread.start()

    chosen = None
    start_time = time.time()
    while time.time() - start_time < 190:
        status_i, instances, raw = list_instances()
        xdd_instances = [
            inst for inst in instances
            if inst.get("challenge_id") == CHALLENGE or inst.get("challenge") == CHALLENGE or inst.get("name") == CHALLENGE
        ]
        report["polls"].append(
            {
                "t": round(time.time() - start_time, 1),
                "status": status_i,
                "count": len(instances),
                "xdd_count": len(xdd_instances),
                "raw": raw[:2000],
            }
        )
        if xdd_instances:
            chosen = xdd_instances[0]
            break
        if not thread.is_alive():
            break
        time.sleep(5)

    thread.join(timeout=1)
    report.update(start_out)

    if chosen is None:
        status_i, instances, raw = list_instances()
        report["final_instances"] = {"status": status_i, "count": len(instances), "raw": raw[:4000]}
        xdd_instances = [
            inst for inst in instances
            if inst.get("challenge_id") == CHALLENGE or inst.get("challenge") == CHALLENGE or inst.get("name") == CHALLENGE
        ]
        chosen = xdd_instances[0] if xdd_instances else None

    if chosen:
        report["target_instance"] = chosen
        report["extracted_urls"] = extract_urls(chosen)
        instance_id = chosen.get("id") or chosen.get("instance_id")
        if instance_id:
            report["delete_response"] = delete_instance(str(instance_id))
    else:
        report["target_instance"] = None
        report["extracted_urls"] = {}

    (ROOT / "19_remote_start_poll.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# remote start poll",
        f"pow_status={report['pow_response']['status']}",
        f"pow_nonce={report.get('pow_solution', {}).get('nonce')}",
        f"cookie_count={report.get('cookie_count')}",
        f"polls={len(report['polls'])}",
        f"start_response={report.get('start_response')}",
        f"start_exception={report.get('start_exception')}",
        f"target_present={report.get('target_instance') is not None}",
        f"urls={report.get('extracted_urls')}",
        f"delete={report.get('delete_response')}",
    ]
    (ROOT / "19_remote_start_poll.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
