#!/usr/bin/env python3
import argparse
import base64
import dataclasses
import datetime as dt
import html
import http.cookiejar
import json
import math
import os
import pickle
import re
import sys
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
COMP_DIR = ATTEMPT_DIR.parents[4] if len(ATTEMPT_DIR.parents) > 4 else None


def utc_stamp():
    return dt.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def now_dir_name():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact_text(data, limit=800):
    if isinstance(data, bytes):
        text = data[:limit].decode("utf-8", "replace")
    else:
        text = str(data)[:limit]
    return text.replace("\r", "\\r").replace("\n", "\\n")


def find_flags(obj):
    flags = set()
    pat = re.compile(r"(?:NHNC|grey)\{[^}\s]{1,300}\}")

    def walk(value):
        if isinstance(value, str):
            flags.update(pat.findall(value))
        elif isinstance(value, bytes):
            try:
                flags.update(pat.findall(value.decode("utf-8", "replace")))
            except Exception:
                pass
        elif isinstance(value, dict):
            for k, v in value.items():
                walk(k)
                walk(v)
        elif isinstance(value, (list, tuple, set)):
            for item in value:
                walk(item)

    walk(obj)
    return sorted(flags)


def json_dumps(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def state_summary(model):
    if not isinstance(model, dict):
        return {"model_type": type(model).__name__}
    state = model.get("state") or {}
    flag_item = None
    for item in model.get("consumables") or []:
        if item.get("id") == "flag-cucumber":
            flag_item = {
                "cost": item.get("cost"),
                "count": item.get("count"),
                "canBuy": item.get("canBuy"),
            }
            break
    return {
        "error": model.get("error"),
        "message": model.get("message"),
        "eventMessage": model.get("eventMessage"),
        "cucumbers": state.get("cucumbers"),
        "totalHarvested": state.get("totalHarvested"),
        "cps": state.get("cps"),
        "perClick": state.get("perClick"),
        "effectivePerClick": state.get("effectivePerClick"),
        "fatigue": state.get("fatigue"),
        "fatigueMultiplier": state.get("fatigueMultiplier"),
        "totalClicks": state.get("totalClicks"),
        "totalUpgrades": state.get("totalUpgrades"),
        "totalBadgeLevels": state.get("totalBadgeLevels"),
        "flagConsumable": flag_item,
        "activeEvents": [
            {
                "id": e.get("id"),
                "remaining": e.get("remaining"),
                "effect": e.get("effect"),
            }
            for e in model.get("activeEvents") or []
        ],
        "eventCooldowns": model.get("eventCooldowns"),
        "flags": find_flags(model),
    }


def is_nonfinite_model(model):
    values = []
    state = model.get("state") if isinstance(model, dict) else None
    if isinstance(state, dict):
        for key in ("cucumbers", "totalHarvested", "cps", "perClick", "effectivePerClick", "fatigueMultiplier"):
            val = state.get(key)
            if isinstance(val, float):
                values.append((key, val))
    return [(key, val) for key, val in values if not math.isfinite(val)]


def redact_env(value):
    if not value:
        return ""
    return f"<redacted:{len(value)} chars>"


def get_nhnc_token():
    token = os.environ.get("NHNC_TOKEN", "").strip()
    if token:
        return token, "env"
    if COMP_DIR is not None:
        token_file = COMP_DIR / ".token"
        try:
            token = token_file.read_text(encoding="utf-8").strip()
            if token:
                return token, "competition-token-file"
        except OSError:
            pass
    return "", ""


@dataclasses.dataclass
class ResponseRecord:
    status: int
    headers: dict
    body: bytes
    json_obj: object
    error: str = ""


class FarmClient:
    def __init__(self, base, outdir, timeout=15):
        self.base = base.rstrip("/") + "/"
        self.outdir = Path(outdir)
        self.timeout = timeout
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.action_token = ""
        self.trace_path = self.outdir / "http_trace.jsonl"
        self.outdir.mkdir(parents=True, exist_ok=True)

    def url(self, path):
        return urllib.parse.urljoin(self.base, path.lstrip("/"))

    def record(self, entry):
        entry["ts"] = utc_stamp()
        with self.trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n")

    def request(self, method, path, body=None, json_body=None, accept="application/json",
                content_type=None, label="", retry_stale=True):
        data = None
        headers = {"Accept": accept}
        request_preview = None
        if json_body is not None:
            request_preview = json_body
            data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
            headers["Content-Type"] = "application/json"
        elif body is not None:
            data = body
            headers["Content-Type"] = content_type or "application/octet-stream"
            request_preview = f"<{len(data)} raw bytes sha256-unavailable>"
        if method.upper() != "GET" and self.action_token:
            headers["X-Action-Token"] = self.action_token
        req = urllib.request.Request(self.url(path), method=method.upper(), data=data, headers=headers)
        status = 0
        response_headers = {}
        response_body = b""
        error_text = ""
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                status = resp.status
                response_headers = dict(resp.headers.items())
                response_body = resp.read()
        except urllib.error.HTTPError as e:
            status = e.code
            response_headers = dict(e.headers.items())
            response_body = e.read()
            error_text = f"HTTPError:{e.code}"
        except Exception as e:
            error_text = f"{type(e).__name__}:{e}"

        json_obj = None
        if response_body:
            ctype = response_headers.get("Content-Type", "")
            text_start = response_body[:1]
            if "json" in ctype or text_start in (b"{", b"["):
                try:
                    json_obj = json.loads(response_body.decode("utf-8"))
                except Exception:
                    json_obj = None
        if isinstance(json_obj, dict) and json_obj.get("actionToken"):
            self.action_token = str(json_obj["actionToken"])

        entry = {
            "label": label or path,
            "method": method.upper(),
            "path": path,
            "status": status,
            "request": request_preview,
            "response_headers": response_headers,
            "response_preview": compact_text(response_body),
            "json": json_obj,
            "summary": state_summary(json_obj) if isinstance(json_obj, dict) else None,
            "error": error_text,
            "action_token_len": len(self.action_token),
            "cookies": [cookie.name for cookie in self.jar],
        }
        self.record(entry)

        if retry_stale and status == 409 and isinstance(json_obj, dict) and json_obj.get("actionToken"):
            self.record({"label": "retry-after-stale-token", "original_label": label or path})
            return self.request(
                method, path, body=body, json_body=json_body, accept=accept,
                content_type=content_type, label=(label or path) + ":retry", retry_stale=False
            )
        return ResponseRecord(status, response_headers, response_body, json_obj, error_text)

    def state(self, label="state"):
        return self.request("GET", "/api/state", label=label)

    def post_json(self, path, payload, label="post"):
        return self.request("POST", path, json_body=payload, label=label)

    def save(self, label="save"):
        return self.request("POST", "/api/save", accept="application/octet-stream", label=label)

    def load(self, blob, label="load"):
        return self.request(
            "POST", "/api/load", body=blob, accept="application/json",
            content_type="application/octet-stream", label=label
        )


def fetch_text(url, timeout=12):
    req = urllib.request.Request(url, headers={"Accept": "text/html,application/json;q=0.9,*/*;q=0.1"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers.items()), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read()


def extract_urls(text):
    urls = set()
    for match in re.findall(r"https?://[A-Za-z0-9_.:-]+/?", text):
        if "chal3.teagod.tech" in match:
            urls.add(match.rstrip("/") + "/")
    for host in re.findall(r"\b[0-9a-f]{16,64}\.chal3\.teagod\.tech(?::8001)?\b", text):
        if ":" not in host:
            host = host + ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(urls)


def maybe_create_instance(base, outdir, timeout=15):
    token, token_source = get_nhnc_token()
    report = {
        "base": base,
        "nhnc_token_present": bool(token),
        "nhnc_token_source": token_source,
        "nhnc_token": redact_env(token),
        "created_candidates": [],
        "error": "",
    }
    if not token:
        (outdir / "instancer_create_summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        return []
    try:
        status, headers, body = fetch_text(base, timeout=timeout)
        page = body.decode("utf-8", "replace")
        action = "/create"
        m = re.search(r"<form[^>]*action=['\"]([^'\"]+)['\"]", page, flags=re.I)
        if m:
            action = html.unescape(m.group(1))
        fields = {}
        for tag in re.findall(r"<input\b[^>]*>", page, flags=re.I):
            name_match = re.search(r"\bname=['\"]([^'\"]+)['\"]", tag, flags=re.I)
            if not name_match:
                continue
            value_match = re.search(r"\bvalue=['\"]([^'\"]*)['\"]", tag, flags=re.I)
            name = html.unescape(name_match.group(1))
            value = html.unescape(value_match.group(1)) if value_match else ""
            fields[name] = value
        fields["token"] = token
        data = urllib.parse.urlencode(fields).encode("utf-8")
        req = urllib.request.Request(
            urllib.parse.urljoin(base.rstrip("/") + "/", action),
            data=data,
            method="POST",
            headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "text/html,*/*;q=0.1"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                create_status = resp.status
                create_headers = dict(resp.headers.items())
                create_body = resp.read()
        except urllib.error.HTTPError as e:
            create_status = e.code
            create_headers = dict(e.headers.items())
            create_body = e.read()
        text = create_body.decode("utf-8", "replace")
        candidates = set(extract_urls(text))
        loc = create_headers.get("Location")
        if loc:
            candidates.update(extract_urls(urllib.parse.urljoin(base.rstrip("/") + "/", loc)))
        report.update({
            "root_status": status,
            "create_status": create_status,
            "create_headers": create_headers,
            "create_response_preview": compact_text(create_body),
            "created_candidates": sorted(candidates),
        })
    except Exception as e:
        report["error"] = f"{type(e).__name__}:{e}"
        report["traceback"] = traceback.format_exc()
    (outdir / "instancer_create_summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report.get("created_candidates") or []


def is_live_game(base, outdir):
    probe = FarmClient(base, outdir / ("liveness-" + re.sub(r"[^A-Za-z0-9_.-]+", "_", base)[:80]))
    resp = probe.state(label="liveness-state")
    ok = resp.status == 200 and isinstance(resp.json_obj, dict) and "state" in resp.json_obj
    return ok, resp


def save_blob(client, label):
    resp = client.save(label=label)
    if resp.status == 200 and resp.body:
        path = client.outdir / f"{label}.bak"
        path.write_bytes(resp.body)
    return resp


def decode_save_blob(blob):
    outer = bytes.fromhex(blob.decode("ascii"))
    digest = outer[-64:].decode("ascii", "replace")
    b64 = outer[:-64]
    raw = base64.b64decode(b64)
    state = pickle.loads(raw)
    return {
        "outer_len": len(blob),
        "inner_len": len(outer),
        "pickle_len": len(raw),
        "digest": digest,
        "state": state,
    }


def write_decoded_save(outdir, label, blob):
    try:
        decoded = decode_save_blob(blob)
        summary = {}
        state = decoded.get("state")
        if isinstance(state, dict):
            for key in ("cucumbers", "totalHarvested", "cps", "perClick", "fatigueMultiplier", "lastUpdate", "startedAt"):
                if key in state:
                    summary[key] = state[key]
            summary["owned"] = state.get("owned")
            summary["activeEvents"] = state.get("activeEvents")
            summary["eventCooldowns"] = state.get("eventCooldowns")
        safe = {
            "outer_len": decoded["outer_len"],
            "inner_len": decoded["inner_len"],
            "pickle_len": decoded["pickle_len"],
            "digest": decoded["digest"],
            "summary": summary,
        }
        (outdir / f"{label}.decoded.json").write_text(json.dumps(safe, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    except Exception as e:
        (outdir / f"{label}.decode_error.txt").write_text(traceback.format_exc(), encoding="utf-8")


def buy_flag(client, label):
    return client.post_json("/api/buy-consumable", {"id": "flag-cucumber"}, label=label)


def redeem_welcome(client):
    return client.post_json("/api/redeem-code", {"code": "WELCOME"}, label="redeem-WELCOME")


def trigger(client, event_id, label=None):
    return client.post_json("/api/trigger-event", {"id": event_id}, label=label or f"trigger-{event_id}")


def buy(client, kind, item_id, label=None):
    path = {
        "upgrade": "/api/buy-upgrade",
        "badge": "/api/buy-badge",
        "consumable": "/api/buy-consumable",
    }[kind]
    return client.post_json(path, {"id": item_id}, label=label or f"buy-{kind}-{item_id}")


def greedy_build_cps(client, max_steps=80):
    bought = []
    for step in range(max_steps):
        state_resp = client.state(label=f"greedy-state-{step:03d}")
        model = state_resp.json_obj
        if not isinstance(model, dict) or "state" not in model:
            break
        candidates = []
        for item in model.get("upgrades") or []:
            if item.get("canBuy"):
                cps = float(item.get("cps") or 0) * float(item.get("multiplier") or 1)
                pc = float(item.get("perClick") or 0)
                score = (cps * 50.0) + pc
                candidates.append(("upgrade", item.get("id"), item.get("cost", 0), score))
        for item in model.get("badges") or []:
            if item.get("canBuy"):
                # Badges unlock the next CPS lane; keep them competitive.
                score = 40.0 if not item.get("owned") else 10.0
                candidates.append(("badge", item.get("id"), item.get("cost", 0), score))
        if not candidates:
            break
        candidates.sort(key=lambda row: (-row[3], float(row[2] or 0)))
        kind, item_id, cost, score = candidates[0]
        resp = buy(client, kind, item_id, label=f"greedy-buy-{step:03d}-{kind}-{item_id}")
        bought.append({"kind": kind, "id": item_id, "cost": cost, "score": score, "status": resp.status, "summary": state_summary(resp.json_obj) if isinstance(resp.json_obj, dict) else None})
        if not isinstance(resp.json_obj, dict) or resp.json_obj.get("error"):
            break
    return bought


def replay_load_accrual(client, outdir, wait_seconds=3.0, repeats=4):
    report = {"wait_seconds": wait_seconds, "repeats": repeats, "loads": []}
    baseline_save = save_blob(client, "accrual-baseline")
    if baseline_save.status != 200 or not baseline_save.body:
        report["error"] = "save failed"
        return report
    write_decoded_save(outdir, "accrual-baseline", baseline_save.body)
    baseline_state = client.state(label="accrual-before-wait").json_obj
    report["baseline"] = state_summary(baseline_state)
    time.sleep(wait_seconds)
    for i in range(repeats):
        resp = client.load(baseline_save.body, label=f"accrual-reload-same-blob-{i}")
        model = resp.json_obj
        report["loads"].append({
            "i": i,
            "status": resp.status,
            "summary": state_summary(model) if isinstance(model, dict) else None,
            "nonfinite": is_nonfinite_model(model) if isinstance(model, dict) else [],
        })
        time.sleep(0.6)
    return report


def event_persistence_probe(client, outdir, cycles=6, wait_seconds=2.0):
    report = {"cycles": [], "wait_seconds": wait_seconds}
    for cycle in range(cycles):
        before = client.state(label=f"event-cycle-{cycle:02d}-before").json_obj
        boom = trigger(client, "boom", label=f"event-cycle-{cycle:02d}-trigger-boom").json_obj
        rain = trigger(client, "rain", label=f"event-cycle-{cycle:02d}-trigger-rain").json_obj
        after_trigger = client.state(label=f"event-cycle-{cycle:02d}-after-trigger").json_obj
        save_resp = save_blob(client, f"event-cycle-{cycle:02d}-save")
        if save_resp.body:
            write_decoded_save(outdir, f"event-cycle-{cycle:02d}-save", save_resp.body)
        time.sleep(wait_seconds)
        load_summary = None
        after_load = None
        if save_resp.status == 200 and save_resp.body:
            load_resp = client.load(save_resp.body, label=f"event-cycle-{cycle:02d}-load-saved")
            load_summary = state_summary(load_resp.json_obj) if isinstance(load_resp.json_obj, dict) else None
            after_load = load_resp.json_obj
        report["cycles"].append({
            "cycle": cycle,
            "before": state_summary(before) if isinstance(before, dict) else None,
            "boom": state_summary(boom) if isinstance(boom, dict) else None,
            "rain": state_summary(rain) if isinstance(rain, dict) else None,
            "after_trigger": state_summary(after_trigger) if isinstance(after_trigger, dict) else None,
            "save_status": save_resp.status,
            "after_load": load_summary,
            "nonfinite_after_load": is_nonfinite_model(after_load) if isinstance(after_load, dict) else [],
        })
        if isinstance(after_load, dict) and find_flags(after_load):
            break
        if isinstance(after_load, dict) and is_nonfinite_model(after_load):
            flag_resp = buy_flag(client, label=f"event-cycle-{cycle:02d}-buy-flag-after-nonfinite")
            report["cycles"][-1]["buy_flag_after_nonfinite"] = state_summary(flag_resp.json_obj) if isinstance(flag_resp.json_obj, dict) else None
            break
    return report


def hacker_and_fatigue_probe(client, outdir):
    report = {"steps": []}
    for event_id in ("hacker", "tired-hands", "cat-keyboard"):
        resp = trigger(client, event_id, label=f"pathology-trigger-{event_id}")
        model = resp.json_obj
        report["steps"].append({
            "event": event_id,
            "status": resp.status,
            "summary": state_summary(model) if isinstance(model, dict) else None,
            "nonfinite": is_nonfinite_model(model) if isinstance(model, dict) else [],
        })
    for i in range(5):
        resp = client.post_json("/api/click", {}, label=f"pathology-click-{i}")
        model = resp.json_obj
        report["steps"].append({
            "event": f"click-{i}",
            "status": resp.status,
            "summary": state_summary(model) if isinstance(model, dict) else None,
            "nonfinite": is_nonfinite_model(model) if isinstance(model, dict) else [],
        })
    save_resp = save_blob(client, "pathology-save")
    if save_resp.body:
        write_decoded_save(outdir, "pathology-save", save_resp.body)
    return report


def run_probe(base, outdir, args):
    client = FarmClient(base, outdir, timeout=args.timeout)
    summary = {
        "base": base,
        "started": utc_stamp(),
        "nonce": args.nonce,
        "errors": [],
        "flags": [],
    }

    state = client.state(label="initial-state")
    summary["initial_state_status"] = state.status
    summary["initial_state"] = state_summary(state.json_obj) if isinstance(state.json_obj, dict) else None
    if state.status != 200 or not isinstance(state.json_obj, dict) or "state" not in state.json_obj:
        summary["errors"].append("not a live game host")
        (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        return summary

    flag0 = buy_flag(client, label="buy-flag-at-initial-balance")
    summary["initial_flag_buy"] = state_summary(flag0.json_obj) if isinstance(flag0.json_obj, dict) else {"status": flag0.status, "body": compact_text(flag0.body)}

    welcome = redeem_welcome(client)
    summary["welcome"] = state_summary(welcome.json_obj) if isinstance(welcome.json_obj, dict) else None

    flag1 = buy_flag(client, label="buy-flag-after-welcome")
    summary["post_welcome_flag_buy"] = state_summary(flag1.json_obj) if isinstance(flag1.json_obj, dict) else {"status": flag1.status, "body": compact_text(flag1.body)}

    bought = greedy_build_cps(client, max_steps=args.greedy_steps)
    summary["greedy_bought"] = bought
    summary["after_greedy"] = state_summary(client.state(label="after-greedy-state").json_obj)

    save_after_greedy = save_blob(client, "after-greedy")
    if save_after_greedy.body:
        write_decoded_save(outdir, "after-greedy", save_after_greedy.body)

    summary["accrual_replay"] = replay_load_accrual(client, outdir, wait_seconds=args.wait, repeats=args.replays)
    summary["event_persistence"] = event_persistence_probe(client, outdir, cycles=args.event_cycles, wait_seconds=args.wait)
    summary["pathology"] = hacker_and_fatigue_probe(client, outdir)

    final = client.state(label="final-state")
    summary["final_state"] = state_summary(final.json_obj) if isinstance(final.json_obj, dict) else None
    if isinstance(final.json_obj, dict) and is_nonfinite_model(final.json_obj):
        flag_resp = buy_flag(client, label="final-buy-flag-after-nonfinite")
        summary["final_buy_flag_after_nonfinite"] = state_summary(flag_resp.json_obj) if isinstance(flag_resp.json_obj, dict) else None

    for key, value in list(summary.items()):
        summary["flags"].extend(find_flags(value))
    summary["flags"] = sorted(set(summary["flags"]))
    summary["finished"] = utc_stamp()
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="Probe cucumber-farm float affordability and accrual logic.")
    parser.add_argument("--base", default="http://chal3.teagod.tech:8001/", help="challenge game or instancer base URL")
    parser.add_argument("--outdir", default="", help="output directory under attempt folder")
    parser.add_argument("--create-if-instancer", action="store_true", help="use NHNC_TOKEN to create an instance if base is an instancer")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--wait", type=float, default=3.0)
    parser.add_argument("--replays", type=int, default=4)
    parser.add_argument("--greedy-steps", type=int, default=80)
    parser.add_argument("--event-cycles", type=int, default=8)
    parser.add_argument("--nonce", default=f"CDX05_FLOAT_{int(time.time())}")
    args = parser.parse_args(argv)

    outdir = Path(args.outdir) if args.outdir else ATTEMPT_DIR / "float-probe-output" / now_dir_name()
    outdir.mkdir(parents=True, exist_ok=True)
    run_meta = {
        "argv": sys.argv,
        "base": args.base,
        "create_if_instancer": args.create_if_instancer,
        "nonce": args.nonce,
        "nhnc_token_present": bool(get_nhnc_token()[0]),
        "nhnc_token_source": get_nhnc_token()[1],
        "nhnc_token": redact_env(get_nhnc_token()[0]),
        "started": utc_stamp(),
    }
    (outdir / "run_meta.json").write_text(json.dumps(run_meta, indent=2), encoding="utf-8")

    bases = [args.base.rstrip("/") + "/"]
    if args.create_if_instancer:
        bases.extend(maybe_create_instance(args.base.rstrip("/") + "/", outdir, timeout=args.timeout))
    # Add chal3 URLs already present in local notes without touching outside challenge folder.
    try:
        local_text = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in CHALLENGE_DIR.rglob("*") if p.is_file() and p.stat().st_size < 1_000_000)
        for url in extract_urls(local_text):
            if url not in bases:
                bases.append(url)
    except Exception:
        pass

    liveness = []
    live_bases = []
    for base in bases:
        ok, resp = is_live_game(base, outdir)
        item = {
            "base": base,
            "live": ok,
            "status": resp.status,
            "summary": state_summary(resp.json_obj) if isinstance(resp.json_obj, dict) else None,
            "body_preview": compact_text(resp.body),
            "error": resp.error,
        }
        liveness.append(item)
        if ok:
            live_bases.append(base)
    (outdir / "liveness.json").write_text(json.dumps(liveness, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

    if not live_bases:
        summary = {
            "error": "no live /api/state host found",
            "bases_checked": bases,
            "liveness": liveness,
            "finished": utc_stamp(),
        }
        (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 2

    final_summaries = []
    for base in live_bases[:1]:
        probe_out = outdir / ("probe-" + re.sub(r"[^A-Za-z0-9_.-]+", "_", base)[:80])
        probe_out.mkdir(parents=True, exist_ok=True)
        final_summaries.append(run_probe(base, probe_out, args))

    aggregate = {
        "outdir": str(outdir),
        "live_bases": live_bases,
        "summaries": final_summaries,
        "flags": sorted(set(flag for s in final_summaries for flag in s.get("flags", []))),
        "finished": utc_stamp(),
    }
    (outdir / "aggregate_summary.json").write_text(json.dumps(aggregate, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps(aggregate, ensure_ascii=False, indent=2, default=str))
    return 0 if aggregate["flags"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
