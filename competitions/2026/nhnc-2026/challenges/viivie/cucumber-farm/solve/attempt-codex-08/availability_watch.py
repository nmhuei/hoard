#!/usr/bin/env python3
import argparse
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "availability-watch"
BASE = "http://chal3.teagod.tech:8001/"
HOSTS = [
    "chal3.teagod.tech:8001",
    "0581bf3c71cb4601a2010860c8e3ba490.chal3.teagod.tech:8001",
    "3fde99a1e0bf4be8ba3de33d3a6265e50.chal3.teagod.tech:8001",
    "9f3700970a214334be8045de7253c5b40.chal3.teagod.tech:8001",
    "b722f3b52ca342aabdb6a6ba9c2ebe490.chal3.teagod.tech:8001",
]
URL_RE = re.compile(r"https?://[a-z0-9._:-]*chal3\.teagod\.tech(?::8001)?[^\s'\"<>)]*", re.I)


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def redact(value):
    if value is None:
        return value
    return re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", str(value))


def token():
    for path in [Path("/work/.token"), Path(".token")]:
        try:
            value = path.read_text().strip()
        except Exception:
            continue
        if 20 <= len(value) <= 300 and "\n" not in value:
            return str(path), value
    return None, None


class Client:
    def __init__(self, timeout=6):
        self.timeout = timeout
        self.jar = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def request(self, method, url, body=None, headers=None):
        headers = dict(headers or {})
        headers.setdefault("User-Agent", "codex-cucumber-availability-watch/08")
        if isinstance(body, str):
            body = body.encode()
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        started = time.time()
        try:
            resp = self.opener.open(req, timeout=self.timeout)
            raw = resp.read(2048)
            status = resp.status
            hdrs = dict(resp.headers.items())
        except urllib.error.HTTPError as e:
            raw = e.read(2048)
            status = e.code
            hdrs = dict(e.headers.items())
        except Exception as e:
            return {"error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2)}
        text = raw.decode("utf-8", "replace")
        return {
            "status": status,
            "elapsed_ms": round((time.time() - started) * 1000, 2),
            "content_type": hdrs.get("Content-Type", ""),
            "set_cookie": redact(hdrs.get("Set-Cookie", "")),
            "body_len_sample": len(raw),
            "markers": markers(text),
            "urls": [redact(u) for u in URL_RE.findall(text)],
            "preview": redact(text[:250]),
        }


def markers(text):
    out = []
    for needle in ["actionToken", "flag-cucumber", "cucumberButton", "若葉睦的小黃瓜農場", "CTF-Instancer", "Internal server error"]:
        if needle in text:
            out.append(needle)
    return out


def check_host(host):
    client = Client()
    base = f"http://{host}/"
    root = client.request("GET", base, headers={"Accept": "text/html,application/json,*/*"})
    state = client.request("GET", urllib.parse.urljoin(base, "api/state"), headers={"Accept": "application/json,text/html,*/*"})
    live = any(m in (state.get("markers") or []) for m in ["actionToken", "flag-cucumber"]) or any(
        m in (root.get("markers") or []) for m in ["cucumberButton", "若葉睦的小黃瓜農場"]
    )
    return {"host": host, "root": root, "api_state": state, "live_game": live}


def create_once(tok):
    client = Client(timeout=8)
    data = urllib.parse.urlencode({"token": tok, "captcha": ""}).encode()
    res = client.request(
        "POST",
        urllib.parse.urljoin(BASE, "/create"),
        body=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json,text/html,*/*"},
    )
    res["preview"] = redact(res.get("preview", ""))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=int, default=300)
    ap.add_argument("--interval", type=int, default=20)
    ap.add_argument("--create-every", type=int, default=60)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    out_path = OUT / f"events-{now_tag()}.jsonl"
    source, tok = token()
    started = time.time()
    next_create = 0
    seen_hosts = list(HOSTS)
    found = None
    with out_path.open("w", encoding="utf-8") as f:
        iteration = 0
        while time.time() - started <= args.seconds:
            event = {
                "t": round(time.time() - started, 2),
                "iteration": iteration,
                "hosts": [],
                "create": None,
            }
            if tok and time.time() >= next_create:
                event["create"] = create_once(tok)
                event["create"]["token_source"] = f"{source} <redacted:{len(tok)}>"
                for u in event["create"].get("urls", []):
                    parsed = urllib.parse.urlparse(u)
                    if parsed.hostname and "chal3.teagod.tech" in parsed.hostname:
                        host = parsed.hostname + (f":{parsed.port}" if parsed.port else ":8001")
                        if host not in seen_hosts:
                            seen_hosts.append(host)
                next_create = time.time() + args.create_every
            for host in seen_hosts:
                result = check_host(host)
                event["hosts"].append(result)
                if result["live_game"]:
                    found = f"http://{host}/"
                    event["found"] = found
                    break
            f.write(json.dumps(event, ensure_ascii=False) + "\n")
            f.flush()
            status_line = {
                "iteration": iteration,
                "t": event["t"],
                "create_status": (event["create"] or {}).get("status"),
                "live": found,
                "host_statuses": [(h["host"], h["root"].get("status"), h["api_state"].get("status"), h["root"].get("markers"), h["api_state"].get("markers")) for h in event["hosts"]],
            }
            print(json.dumps(status_line, ensure_ascii=False), flush=True)
            if found:
                break
            iteration += 1
            time.sleep(args.interval)
    summary = {
        "events": str(out_path.relative_to(ROOT)),
        "found": found,
        "elapsed": round(time.time() - started, 2),
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else "",
    }
    summary_path = OUT / f"summary-{now_tag()}.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(summary_path.relative_to(ROOT)), **summary}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
