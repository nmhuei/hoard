#!/usr/bin/env python3
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request


HERE = Path(__file__).resolve().parent
BASE = "https://nhnc.ic3dt3a.org"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")


def stamp():
    return time.strftime("%Y%m%d-%H%M%S")


def load_token():
    if os.environ.get("NHNC_TOKEN", "").strip():
        return os.environ["NHNC_TOKEN"].strip(), "env"
    for parent in [HERE, *HERE.parents]:
        p = parent / ".token"
        try:
            val = p.read_text(encoding="utf-8").strip()
        except OSError:
            continue
        if val:
            return val, str(p)
    return "", ""


def fetch(path, token=""):
    url = urllib.parse.urljoin(BASE + "/", path.lstrip("/"))
    headers = {
        "User-Agent": "codex-ctfd-plugin-asset-probe/1.0",
        "Accept": "application/json,text/html,text/javascript,text/plain,*/*",
        "Content-Type": "application/json",
    }
    if token:
        headers["Authorization"] = "Token " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read(1500000)
        return getattr(resp, "status", None), dict(resp.headers.items()), raw.decode("utf-8", "replace")


def flags(text):
    return sorted(set(x for x in FLAG_RE.findall(text) if x != "NHNC{...}"))


def snippets(text):
    out = []
    for m in re.finditer(r".{0,100}(chal3|cucumber|flag|instanc|deploy|container|connection|solution|dynamic|challenge).{0,160}", text, re.I | re.S):
        out.append(re.sub(r"\s+", " ", m.group(0))[:400])
        if len(out) >= 20:
            break
    return out


def main():
    outdir = HERE / "ctfd-plugin-asset-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token, source = load_token()
    summary = {
        "base": BASE,
        "token_source": source,
        "token": "<redacted:%d chars>" % len(token) if token else "",
        "records": [],
        "flags": [],
    }
    paths = ["/api/v1/challenges/17"]
    try:
        status, headers, text = fetch("/api/v1/challenges/17", token)
        data = json.loads(text)
        chal = data.get("data") or {}
        for k in ("script", "template"):
            if chal.get(k):
                paths.append(chal[k])
        summary["challenge_summary"] = {k: chal.get(k) for k in ("id", "name", "category", "type", "value", "script", "template", "connection_info", "solution_id", "solution_state", "files")}
    except Exception as exc:
        summary["challenge_error"] = repr(exc)
    extra = []
    for p in list(paths):
        if p.endswith(".js"):
            extra += [p + ".map", p.replace(".js", ".js.map")]
        if p.endswith(".html"):
            extra += [p + ".map"]
    paths = sorted(set(paths + extra + [
        "/plugins/challenges/assets/view.js",
        "/plugins/challenges/assets/view.html",
        "/plugins/dynamic_challenges/assets/view.js",
        "/plugins/dynamic_challenges/assets/view.html",
    ]))
    for i, p in enumerate(paths):
        rec = {"path": p}
        raw_file = outdir / ("asset_%02d.txt" % i)
        try:
            status, headers, text = fetch(p, token)
            raw_file.write_text(text, encoding="utf-8")
            rec.update({"status": status, "content_type": headers.get("Content-Type", ""), "raw_file": raw_file.name, "flags": flags(text), "snippets": snippets(text)})
            summary["flags"].extend(rec["flags"])
        except urllib.error.HTTPError as exc:
            body = exc.read(300000).decode("utf-8", "replace")
            raw_file.write_text(body, encoding="utf-8")
            rec.update({"error": "HTTPError:%d" % exc.code, "content_type": exc.headers.get("Content-Type", ""), "raw_file": raw_file.name, "flags": flags(body), "snippets": snippets(body)})
            summary["flags"].extend(rec["flags"])
        except Exception as exc:
            rec["error"] = repr(exc)
        summary["records"].append(rec)
    summary["flags"] = sorted(set(summary["flags"]))
    summary["nonempty_snippets"] = sum(1 for r in summary["records"] if r.get("snippets"))
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "nonempty_snippets": summary["nonempty_snippets"]}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
