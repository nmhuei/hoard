#!/usr/bin/env python3
import json
from pathlib import Path
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request


HERE = Path(__file__).resolve().parent
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

QUERIES = [
    '"flag-cucumber"',
    '"chal3.teagod.tech"',
    '"cucumber farm" "NHNC"',
    '"cucumber farm" "flag-cucumber"',
    '"gAWVNAEAAAAAAAB9lCiMCWN1Y3VtYmVyc5"',
    '"bdd996f7c6db852dbb08e3eccde83c8c1a8bc003e3ed5aad605e31f9a9b33a50"',
    '"itsneversun" "Mutsumi"',
    '"Wakaba Mutsumi Farm"',
    '"若葉睦的小黃瓜農場"',
]


def stamp():
    return time.strftime("%Y%m%d-%H%M%S")


def flags(text):
    return sorted(set(x for x in FLAG_RE.findall(text) if x != "NHNC{...}"))


def run(cmd, cwd):
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=45)
        return {
            "cmd": cmd,
            "returncode": proc.returncode,
            "stdout": proc.stdout.decode("utf-8", "replace"),
            "stderr": proc.stderr.decode("utf-8", "replace"),
        }
    except Exception as exc:
        return {"cmd": cmd, "error": repr(exc), "stdout": "", "stderr": ""}


def rest_search(query):
    url = "https://api.github.com/search/code?" + urllib.parse.urlencode({"q": query + " is:public", "per_page": "10"})
    req = urllib.request.Request(url, headers={"User-Agent": "codex-public-code-search/1.0", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read(500000)
            return {"status": resp.status, "headers": dict(resp.headers.items()), "text": raw.decode("utf-8", "replace")}
    except urllib.error.HTTPError as exc:
        return {"error": "HTTPError:%d" % exc.code, "headers": dict(exc.headers.items()), "text": exc.read(200000).decode("utf-8", "replace")}
    except Exception as exc:
        return {"error": repr(exc), "text": ""}


def summarize_json(text):
    try:
        data = json.loads(text)
    except Exception:
        return []
    rows = []
    if isinstance(data, list):
        iterable = data
    else:
        iterable = data.get("items") or []
    for item in iterable[:20]:
        repo = item.get("repository") or {}
        rows.append(
            {
                "name": item.get("name"),
                "path": item.get("path"),
                "html_url": item.get("html_url") or item.get("url"),
                "repo": repo.get("full_name") or item.get("repository"),
            }
        )
    return rows


def main():
    outdir = HERE / "github-api-code-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    gh = shutil.which("gh")
    summary = {"gh_available": bool(gh), "records": [], "flags": []}
    if gh:
        auth = run([gh, "auth", "status"], outdir)
        # Keep only status shape, not any possible account details in final summary.
        summary["gh_auth_status"] = {"returncode": auth.get("returncode"), "stderr_has_logged_in": "Logged in" in auth.get("stderr", "") or "Logged in" in auth.get("stdout", "")}
    for i, q in enumerate(QUERIES):
        rec = {"query": q}
        if gh:
            cmd = [gh, "search", "code", q + " is:public", "--limit", "20", "--json", "path,repository,url"]
            got = run(cmd, outdir)
            raw_file = outdir / ("gh_%02d.json" % i)
            raw_file.write_text(got.get("stdout", "") + "\n--- STDERR ---\n" + got.get("stderr", ""), encoding="utf-8")
            rec["gh"] = {
                "returncode": got.get("returncode"),
                "raw_file": raw_file.name,
                "stderr_preview": got.get("stderr", "")[:500],
                "flags": flags(got.get("stdout", "")),
                "hits": summarize_json(got.get("stdout", "")),
            }
            summary["flags"].extend(rec["gh"]["flags"])
        rest = rest_search(q)
        rest_file = outdir / ("rest_%02d.txt" % i)
        rest_file.write_text(rest.get("text", ""), encoding="utf-8")
        rec["rest"] = {
            "status": rest.get("status"),
            "error": rest.get("error"),
            "raw_file": rest_file.name,
            "flags": flags(rest.get("text", "")),
            "hits": summarize_json(rest.get("text", "")),
            "rate_remaining": (rest.get("headers") or {}).get("X-RateLimit-Remaining"),
        }
        summary["flags"].extend(rec["rest"]["flags"])
        summary["records"].append(rec)
        time.sleep(0.5)
    summary["flags"] = sorted(set(summary["flags"]))
    summary["nonempty_hits"] = sum(1 for r in summary["records"] if r.get("gh", {}).get("hits") or r.get("rest", {}).get("hits"))
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "nonempty_hits": summary["nonempty_hits"], "gh_available": summary["gh_available"]}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
