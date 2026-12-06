#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
COMP_DIR = ATTEMPT_DIR.parents[4]
TOKEN_FILE = COMP_DIR / ".token"
INSTANCER = "http://chal3.teagod.tech:8001/"
UA = "codex-cucumber-farm-float-liveness-watch/1.0"
FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,200}\}")


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(text: str, limit: int = 1200) -> str:
    text = re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", text)
    return text[:limit].replace("\r", "\\r").replace("\n", "\\n")


def extract_urls(text: str) -> list[str]:
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}[0-9]?\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def make_opener():
    return urllib.request.build_opener(NoRedirect)


def request(opener, method: str, path: str, data: bytes | None = None, headers: dict | None = None) -> tuple[dict, str]:
    req = urllib.request.Request(urllib.parse.urljoin(INSTANCER, path), method=method, data=data, headers=headers or {})
    try:
        with opener.open(req, timeout=18) as resp:
            body = resp.read().decode("utf-8", "replace")
            return {
                "method": method,
                "path": path,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "error": "",
            }, body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return {
            "method": method,
            "path": path,
            "status": e.code,
            "headers": dict(e.headers.items()),
            "error": f"HTTPError:{e.code}",
        }, body
    except Exception as e:
        return {
            "method": method,
            "path": path,
            "status": 0,
            "headers": {},
            "error": f"{type(e).__name__}:{e}",
        }, ""


def probe_state(base: str) -> dict:
    url = base.rstrip("/") + "/api/state"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json,*/*", "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read(1200).decode("utf-8", "replace")
            return {"base": base, "status": resp.status, "live": "cucumbers" in body, "body_preview": compact(body)}
    except urllib.error.HTTPError as e:
        body = e.read(800).decode("utf-8", "replace")
        return {"base": base, "status": e.code, "live": False, "body_preview": compact(body), "error": f"HTTPError:{e.code}"}
    except Exception as e:
        return {"base": base, "status": 0, "live": False, "body_preview": "", "error": f"{type(e).__name__}:{e}"}


def run_float_probe(base: str, nonce: str, outdir: Path) -> dict:
    log_path = outdir / f"float_probe_{nonce}.log"
    cmd = [sys.executable, str(ATTEMPT_DIR / "float_affordability_probe.py"), "--base", base, "--nonce", nonce]
    started = time.time()
    proc = subprocess.run(cmd, cwd=str(COMP_DIR), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=240)
    log_path.write_text(proc.stdout, encoding="utf-8")
    flags = sorted(set(FLAG_RE.findall(proc.stdout)))
    return {
        "cmd": cmd,
        "returncode": proc.returncode,
        "elapsed_sec": round(time.time() - started, 2),
        "log": str(log_path),
        "flags": flags,
        "stdout_preview": compact(proc.stdout, 2000),
    }


def one_attempt(token: str, index: int, outdir: Path) -> dict:
    opener = make_opener()
    headers = {"User-Agent": UA, "Accept": "text/html,application/json,*/*"}
    rec_root, body_root = request(opener, "GET", "/", headers=headers)
    form = urllib.parse.urlencode({"token": token, "captcha": ""}).encode("utf-8")
    rec_create, body_create = request(
        opener,
        "POST",
        "/create",
        data=form,
        headers={**headers, "Content-Type": "application/x-www-form-urlencoded"},
    )
    rec_after, body_after = request(opener, "GET", "/", headers=headers)
    merged = "\n".join([body_root, body_create, body_after, json.dumps(rec_create.get("headers", {}))])
    urls = extract_urls(merged)
    liveness = [probe_state(url) for url in urls]
    live = [item for item in liveness if item.get("live")]
    result = {
        "attempt": index,
        "ts": dt.datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
        "root": {**rec_root, "body_preview": compact(body_root)},
        "create": {**rec_create, "body_preview": compact(body_create)},
        "root_after": {**rec_after, "body_preview": compact(body_after)},
        "candidate_urls": urls,
        "liveness": liveness,
        "live": live,
        "float_probe": None,
    }
    if live:
        nonce = f"CDX05_WATCH_{stamp()}_{index}"
        result["float_probe"] = run_float_probe(live[0]["base"], nonce, outdir)
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--attempts", type=int, default=12)
    parser.add_argument("--sleep", type=float, default=45.0)
    args = parser.parse_args()
    outdir = ATTEMPT_DIR / "float-liveness-watch" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    summary = {
        "approach": "detached retry watcher for instancer availability then float affordability probe",
        "token": f"<redacted:{len(token)} chars>",
        "instancer": INSTANCER,
        "attempts_requested": args.attempts,
        "sleep": args.sleep,
        "records": [],
        "flags": [],
    }
    summary_path = outdir / "summary.json"
    for idx in range(1, args.attempts + 1):
        result = one_attempt(token, idx, outdir)
        summary["records"].append(result)
        if result.get("float_probe"):
            summary["flags"].extend(result["float_probe"].get("flags", []))
        summary["flags"] = sorted(set(summary["flags"]))
        summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps({
            "attempt": idx,
            "create_status": result["create"]["status"],
            "candidate_urls": result["candidate_urls"],
            "live": result["live"],
            "flags": summary["flags"],
        }, ensure_ascii=False), flush=True)
        if summary["flags"]:
            return 0
        if result["live"]:
            return 1
        if idx < args.attempts:
            time.sleep(args.sleep)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
