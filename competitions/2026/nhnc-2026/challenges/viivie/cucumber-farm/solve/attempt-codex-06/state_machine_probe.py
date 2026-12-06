#!/usr/bin/env python3
import argparse
import datetime as dt
import html
import http.cookiejar
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
COMP_DIR = ATTEMPT_DIR.parents[4]
INSTANCER_BASE = "http://chal3.teagod.tech:8001/"
FLAG_RE = re.compile(r"NHNC\{[^}\s]{1,300}\}")


def utc_now():
    return dt.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(data, limit=500):
    if isinstance(data, bytes):
        text = data[:limit].decode("utf-8", "replace")
    else:
        text = str(data)[:limit]
    return text.replace("\r", "\\r").replace("\n", "\\n")


def redacted(value):
    if not value:
        return ""
    return f"<redacted:{len(value)} chars>"


def load_token():
    token = os.environ.get("NHNC_TOKEN", "").strip()
    if token:
        return token, "env"
    token_path = COMP_DIR / ".token"
    try:
        token = token_path.read_text(encoding="utf-8").strip()
        if token:
            return token, "competition-token-file"
    except OSError:
        pass
    return "", ""


def find_flags(value):
    flags = set()

    def walk(obj):
        if isinstance(obj, str):
            flags.update(FLAG_RE.findall(obj))
        elif isinstance(obj, bytes):
            flags.update(FLAG_RE.findall(obj.decode("utf-8", "replace")))
        elif isinstance(obj, dict):
            for k, v in obj.items():
                walk(k)
                walk(v)
        elif isinstance(obj, (list, tuple, set)):
            for item in obj:
                walk(item)

    walk(value)
    return sorted(flag for flag in flags if flag != "NHNC{...}")


def extract_urls(text):
    urls = set()
    for raw in re.findall(r"https?://[A-Za-z0-9_.:-]+/?", text):
        if "chal3.teagod.tech" not in raw:
            continue
        urls.add(raw.rstrip("/") + "/")
    for host in re.findall(r"\b[A-Fa-f0-9]{32}\.chal3\.teagod\.tech(?::8001)?\b", text):
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    urls.add(INSTANCER_BASE)
    return urls


def local_candidate_urls():
    paths = [
        CHALLENGE_DIR / "README.md",
        CHALLENGE_DIR / "solve" / "INBOX.md",
    ]
    paths.extend((CHALLENGE_DIR / "solve").glob("attempt-*/findings.md"))
    paths.extend((CHALLENGE_DIR / "solve").glob("attempt-*/*.sh"))
    found = set()
    for path in paths:
        try:
            found.update(extract_urls(path.read_text(encoding="utf-8", errors="replace")))
        except OSError:
            pass
    return sorted(found)


class HttpClient:
    def __init__(self, base, outdir, timeout=10):
        self.base = base.rstrip("/") + "/"
        self.timeout = timeout
        self.outdir = Path(outdir)
        self.outdir.mkdir(parents=True, exist_ok=True)
        self.trace_path = self.outdir / "http_trace.jsonl"
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.action_token = ""

    def url(self, path):
        return urllib.parse.urljoin(self.base, path.lstrip("/"))

    def record(self, entry):
        entry["ts"] = utc_now()
        entry["base"] = self.base
        if "request_headers" in entry:
            headers = dict(entry["request_headers"])
            if headers.get("X-Action-Token"):
                headers["X-Action-Token"] = redacted(headers["X-Action-Token"])
            entry["request_headers"] = headers
        with self.trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n")

    def request(self, method, path, body=None, json_body=None, headers=None, label=None, retry_stale=True):
        headers = dict(headers or {})
        headers.setdefault("User-Agent", "codex-cucumber-farm-state-probe/1.0")
        headers.setdefault("Accept", "application/json")
        data = None
        preview = None
        if json_body is not None:
            data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
            preview = json_body
        elif body is not None:
            data = body
            preview = f"<{len(body)} raw bytes>"
            headers.setdefault("Content-Type", "application/octet-stream")
        if method.upper() != "GET" and self.action_token and "X-Action-Token" not in headers:
            headers["X-Action-Token"] = self.action_token
        req = urllib.request.Request(self.url(path), method=method.upper(), data=data, headers=headers)
        status = 0
        resp_headers = {}
        resp_body = b""
        err = ""
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                status = resp.status
                resp_headers = dict(resp.headers.items())
                resp_body = resp.read()
        except urllib.error.HTTPError as e:
            status = e.code
            resp_headers = dict(e.headers.items())
            resp_body = e.read()
            err = f"HTTPError:{e.code}"
        except Exception as e:
            err = f"{type(e).__name__}:{e}"
        obj = None
        if resp_body[:1] in (b"{", b"[") or "json" in resp_headers.get("Content-Type", ""):
            try:
                obj = json.loads(resp_body.decode("utf-8"))
            except Exception:
                obj = None
        if isinstance(obj, dict) and obj.get("actionToken"):
            self.action_token = str(obj["actionToken"])
        entry = {
            "label": label or path,
            "method": method.upper(),
            "path": path,
            "status": status,
            "request_preview": preview,
            "request_headers": headers,
            "response_headers": resp_headers,
            "response_preview": compact(resp_body),
            "json": obj,
            "summary": summarize_model(obj),
            "error": err,
            "cookie_names": [cookie.name for cookie in self.jar],
            "action_token_len": len(self.action_token),
            "flags": find_flags(obj) + find_flags(resp_body),
        }
        self.record(entry)
        if retry_stale and status == 409 and isinstance(obj, dict) and obj.get("actionToken"):
            self.record({"label": "retry-after-stale-token", "original": label or path})
            return self.request(method, path, body=body, json_body=json_body, headers=headers, label=(label or path) + ":retry", retry_stale=False)
        return status, resp_headers, resp_body, obj, err

    def get_state(self, label="state"):
        return self.request("GET", "/api/state", label=label)

    def post_json(self, path, payload, label=None):
        return self.request("POST", path, json_body=payload, label=label or path)

    def save(self, label="save"):
        status, headers, body, obj, err = self.request(
            "POST", "/api/save", headers={"Accept": "application/octet-stream"}, label=label
        )
        return status, headers, body, obj, err

    def load(self, blob, label="load"):
        return self.request("POST", "/api/load", body=blob, headers={"Accept": "application/json"}, label=label)


def summarize_model(obj):
    if not isinstance(obj, dict):
        return None
    state = obj.get("state") or {}
    flag_item = None
    for item in obj.get("consumables") or []:
        if item.get("id") == "flag-cucumber":
            flag_item = {
                "cost": item.get("cost"),
                "count": item.get("count"),
                "canBuy": item.get("canBuy"),
            }
    return {
        "error": obj.get("error"),
        "message": obj.get("message"),
        "eventMessage": obj.get("eventMessage"),
        "cucumbers": state.get("cucumbers"),
        "totalHarvested": state.get("totalHarvested"),
        "totalClicks": state.get("totalClicks"),
        "perClick": state.get("perClick"),
        "effectivePerClick": state.get("effectivePerClick"),
        "cps": state.get("cps"),
        "fatigue": state.get("fatigue"),
        "fatigueMultiplier": state.get("fatigueMultiplier"),
        "totalUpgrades": state.get("totalUpgrades"),
        "totalBadgeLevels": state.get("totalBadgeLevels"),
        "activeEvents": [
            {"id": item.get("id"), "remaining": item.get("remaining")}
            for item in obj.get("activeEvents") or []
        ],
        "flagConsumable": flag_item,
        "flags": find_flags(obj),
    }


def first_flag_from_response(resp_tuple):
    status, headers, body, obj, err = resp_tuple
    flags = find_flags(obj) + find_flags(body)
    return flags[0] if flags else ""


def parse_instancer_form(body):
    text = body.decode("utf-8", "replace")
    action = "/create"
    m = re.search(r"<form[^>]+action=['\"]([^'\"]+)['\"]", text, re.I)
    if m:
        action = html.unescape(m.group(1))
    fields = {}
    for m in re.finditer(r"<input\b[^>]*>", text, re.I):
        tag = m.group(0)
        name_m = re.search(r"\bname=['\"]?([^'\"\s>]+)", tag, re.I)
        if not name_m:
            continue
        value_m = re.search(r"\bvalue=['\"]([^'\"]*)['\"]", tag, re.I)
        fields[html.unescape(name_m.group(1))] = html.unescape(value_m.group(1)) if value_m else ""
    return action, fields


def create_instance(outdir):
    token, source = load_token()
    result = {
        "token_source": source,
        "token": redacted(token),
        "attempted": bool(token),
        "candidates": [],
        "steps": [],
    }
    if not token:
        return result
    client = HttpClient(INSTANCER_BASE, outdir / "instancer")
    root = client.request("GET", "/", label="instancer-root", retry_stale=False)
    result["steps"].append({"label": "root", "status": root[0], "preview": compact(root[2])})
    action, fields = parse_instancer_form(root[2])
    fields["token"] = token
    body = urllib.parse.urlencode(fields).encode("utf-8")
    status, headers, resp_body, obj, err = client.request(
        "POST",
        action,
        body=body,
        headers={"Accept": "text/html,application/json", "Content-Type": "application/x-www-form-urlencoded"},
        label="instancer-create",
        retry_stale=False,
    )
    text = resp_body.decode("utf-8", "replace")
    result["steps"].append({
        "label": "create",
        "status": status,
        "content_type": headers.get("Content-Type", ""),
        "location": headers.get("Location", ""),
        "preview": compact(resp_body),
        "error": err,
    })
    result["candidates"].extend(extract_urls(text))
    if headers.get("Location"):
        result["candidates"].extend(extract_urls(headers["Location"]))
    root2 = client.request("GET", "/", label="instancer-root-after-create", retry_stale=False)
    result["steps"].append({"label": "root_after_create", "status": root2[0], "preview": compact(root2[2])})
    result["candidates"].extend(extract_urls(root2[2].decode("utf-8", "replace")))
    result["candidates"] = sorted(set(result["candidates"]))
    return result


def validate_host(base, outdir):
    client = HttpClient(base, outdir / ("host-" + re.sub(r"[^A-Za-z0-9]+", "_", base)[:80]))
    state = client.get_state("validate-state")
    live = state[0] == 200 and isinstance(state[3], dict) and isinstance(state[3].get("state"), dict)
    return live, client, {
        "base": base,
        "status": state[0],
        "preview": compact(state[2]),
        "summary": summarize_model(state[3]),
        "error": state[4],
    }


def best_purchase(model):
    if not isinstance(model, dict):
        return None
    choices = []
    for up in model.get("upgrades") or []:
        if up.get("canBuy"):
            gain = float(up.get("cps") or 0) * 50.0 + float(up.get("perClick") or 0)
            choices.append(("upgrade", up.get("id"), float(up.get("cost") or 0), gain))
    for badge in model.get("badges") or []:
        if badge.get("canBuy"):
            owned_bonus = 100.0 if not badge.get("owned") else 0.0
            choices.append(("badge", badge.get("id"), float(badge.get("cost") or 0), owned_bonus))
    if not choices:
        return None
    choices.sort(key=lambda item: (-item[3], item[2]))
    return choices[0]


def buy_best_available(client, max_buys=25):
    buys = []
    last_obj = None
    for i in range(max_buys):
        resp = client.get_state(f"buy-loop-state-{i}")
        last_obj = resp[3]
        flag = first_flag_from_response(resp)
        if flag:
            return buys, last_obj, flag
        choice = best_purchase(resp[3])
        if not choice:
            break
        kind, item_id, cost, score = choice
        if kind == "upgrade":
            action = client.post_json("/api/buy-upgrade", {"id": item_id}, label=f"buy-upgrade-{item_id}")
        else:
            action = client.post_json("/api/buy-badge", {"id": item_id}, label=f"buy-badge-{item_id}")
        buys.append({"kind": kind, "id": item_id, "cost": cost, "score": score, "status": action[0], "summary": summarize_model(action[3])})
        last_obj = action[3]
        flag = first_flag_from_response(action)
        if flag:
            return buys, last_obj, flag
    return buys, last_obj, ""


def try_buy_flag(client, label):
    resp = client.post_json("/api/buy-consumable", {"id": "flag-cucumber"}, label=label)
    return resp, first_flag_from_response(resp)


def run_state_machine(client, outdir, max_cycles=60, sleep_seconds=0.05):
    result = {"cycles": [], "flags": [], "initial_buys": [], "final_summary": None}
    for label, payload in [
        ("redeem-welcome", {"code": "WELCOME"}),
    ]:
        resp = client.post_json("/api/redeem-code", payload, label=label)
        flag = first_flag_from_response(resp)
        if flag:
            result["flags"].append(flag)
            return result
    buys, last_obj, flag = buy_best_available(client, max_buys=40)
    result["initial_buys"] = buys
    if flag:
        result["flags"].append(flag)
        return result
    save_resp = client.save("post-initial-save")
    current_blob = save_resp[2] if save_resp[0] == 200 else b""
    for cycle in range(max_cycles):
        cycle_record = {"cycle": cycle, "actions": []}
        for event_id in ("cat-keyboard", "boom", "rain"):
            resp = client.post_json("/api/trigger-event", {"id": event_id}, label=f"cycle-{cycle}-event-{event_id}")
            cycle_record["actions"].append({"event": event_id, "status": resp[0], "summary": summarize_model(resp[3])})
            flag = first_flag_from_response(resp)
            if flag:
                result["flags"].append(flag)
                result["cycles"].append(cycle_record)
                return result
        if sleep_seconds > 0:
            time.sleep(sleep_seconds)
            tick = client.get_state(f"cycle-{cycle}-tick-state")
            cycle_record["actions"].append({"event": "tick-state", "status": tick[0], "summary": summarize_model(tick[3])})
        save_resp = client.save(f"cycle-{cycle}-save")
        if save_resp[0] == 200:
            current_blob = save_resp[2]
            load_resp = client.load(current_blob, label=f"cycle-{cycle}-load-same-save-reset-cooldowns")
            cycle_record["load_summary"] = summarize_model(load_resp[3])
            flag = first_flag_from_response(load_resp)
            if flag:
                result["flags"].append(flag)
                result["cycles"].append(cycle_record)
                return result
        buys, last_obj, flag = buy_best_available(client, max_buys=15)
        cycle_record["buys"] = buys
        cycle_record["end_summary"] = summarize_model(last_obj)
        result["cycles"].append(cycle_record)
        if flag:
            result["flags"].append(flag)
            return result
        flag_resp, flag = try_buy_flag(client, label=f"cycle-{cycle}-flag-buy")
        cycle_record["flag_buy"] = {"status": flag_resp[0], "summary": summarize_model(flag_resp[3]), "preview": compact(flag_resp[2])}
        if flag:
            result["flags"].append(flag)
            return result
        summary = cycle_record.get("end_summary") or {}
        flag_item = (summary.get("flagConsumable") or {})
        if flag_item.get("canBuy"):
            result["flag_can_buy_seen"] = True
    final = client.get_state("final-state")
    result["final_summary"] = summarize_model(final[3])
    return result


def main():
    ap = argparse.ArgumentParser(description="Attempt-06 state-machine invariant probe.")
    ap.add_argument("--base", action="append", default=[], help="Known live game base URL.")
    ap.add_argument("--max-cycles", type=int, default=60)
    ap.add_argument("--sleep", type=float, default=0.05)
    ap.add_argument("--out-root", default=str(ATTEMPT_DIR / "state-machine-probe"))
    args = ap.parse_args()

    outdir = Path(args.out_root) / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    summary = {
        "started": utc_now(),
        "outdir": str(outdir),
        "token_available": bool(load_token()[0]),
        "token_source": load_token()[1],
        "created_instance": None,
        "candidate_urls": [],
        "validated": [],
        "live_base": "",
        "result": None,
        "flags": [],
    }

    created = create_instance(outdir)
    summary["created_instance"] = created
    candidates = set(args.base)
    candidates.update(local_candidate_urls())
    candidates.update(created.get("candidates") or [])
    candidates = {url.rstrip("/") + "/" for url in candidates if "chal3.teagod.tech" in url}
    summary["candidate_urls"] = sorted(candidates)
    live_client = None
    live_base = ""
    for base in sorted(candidates):
        live, client, info = validate_host(base, outdir)
        summary["validated"].append(info)
        if live and not live_client:
            live_client = client
            live_base = base
    summary["live_base"] = live_base
    if live_client:
        result = run_state_machine(live_client, outdir, max_cycles=args.max_cycles, sleep_seconds=args.sleep)
        summary["result"] = result
        summary["flags"] = result.get("flags") or []
    summary["finished"] = utc_now()
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "outdir": str(outdir),
        "live_base": summary["live_base"],
        "candidate_count": len(summary["candidate_urls"]),
        "validated_count": len(summary["validated"]),
        "create_statuses": [step.get("status") for step in (created.get("steps") or [])],
        "flags": summary["flags"],
        "final_summary": (summary.get("result") or {}).get("final_summary"),
    }, ensure_ascii=False, indent=2, sort_keys=True))
    for flag in summary["flags"]:
        print(f"FLAG {flag}")
    return 0 if summary["flags"] else 2


if __name__ == "__main__":
    sys.exit(main())
