#!/usr/bin/env python3
import html
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request


BASE = "https://nhnc.ic3dt3a.org"
TEAM_IDS = [488, 339, 153]
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")
URL_RE = re.compile(r"https?://[^\s\"'<>]+")


def stamp():
    return time.strftime("%Y%m%d-%H%M%S")


def token_path():
    return Path(__file__).resolve().parents[4] / ".token"


def load_token():
    env = os.environ.get("NHNC_TOKEN", "").strip()
    if env:
        return env, "env"
    try:
        val = token_path().read_text(encoding="utf-8").strip()
        if val:
            return val, "competition-token-file"
    except OSError:
        pass
    return "", ""


def fetch(url, token="", max_bytes=1000000):
    headers = {
        "User-Agent": "codex-solver-profile-probe/1.0",
        "Accept": "application/json,text/html,*/*;q=0.8",
        "Content-Type": "application/json",
    }
    if token:
        headers["Authorization"] = "Token " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return getattr(resp, "status", None), dict(resp.headers.items()), resp.read(max_bytes)


def text(raw):
    return raw.decode("utf-8", "replace")


def find_flags(s):
    return sorted(set(FLAG_RE.findall(s)))


def extract_links(s):
    links = set()
    for u in URL_RE.findall(s):
        u = html.unescape(u).rstrip(").,;]")
        if "nhnc.ic3dt3a.org" in u:
            continue
        links.add(u)
    for href in re.findall(r'href=["\']([^"\']+)["\']', s, re.I):
        href = html.unescape(href)
        if href.startswith("//"):
            href = "https:" + href
        if href.startswith("http") and "nhnc.ic3dt3a.org" not in href:
            links.add(href.rstrip(").,;]"))
    return sorted(links)


def summarize_json(obj):
    out = {}
    if isinstance(obj, dict):
        data = obj.get("data") if isinstance(obj.get("data"), dict) else obj
        for key in ("id", "name", "website", "affiliation", "country", "place", "score", "oauth_id"):
            if key in data:
                out[key] = data.get(key)
        members = data.get("members")
        if isinstance(members, list):
            out["members"] = [
                {k: m.get(k) for k in ("id", "name", "website", "affiliation", "country") if k in m}
                for m in members[:20]
                if isinstance(m, dict)
            ]
    return out


def main():
    attempt_dir = Path(__file__).resolve().parent
    outdir = attempt_dir / "solver-profile-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    token, token_source = load_token()
    records = []
    all_links = set()
    flags = []
    for team_id in TEAM_IDS:
        for label, url in (
            ("api", BASE + "/api/v1/teams/%d" % team_id),
            ("html", BASE + "/teams/%d" % team_id),
        ):
            rec = {"team_id": team_id, "kind": label, "url": url}
            raw_file = outdir / ("team_%d_%s.txt" % (team_id, label))
            try:
                status, headers, raw = fetch(url, token=token)
                body = text(raw)
                raw_file.write_text(body, encoding="utf-8")
                rec.update({"status": status, "content_type": headers.get("Content-Type", ""), "raw_file": raw_file.name, "flags": find_flags(body), "links": extract_links(body)})
                flags.extend(rec["flags"])
                all_links.update(rec["links"])
                try:
                    rec["json_summary"] = summarize_json(json.loads(body))
                except Exception:
                    pass
            except urllib.error.HTTPError as exc:
                body = text(exc.read(200000))
                raw_file.write_text(body, encoding="utf-8")
                rec.update({"error": "HTTPError:%s" % exc.code, "content_type": exc.headers.get("Content-Type", ""), "raw_file": raw_file.name, "flags": find_flags(body), "links": extract_links(body)})
                flags.extend(rec["flags"])
                all_links.update(rec["links"])
            except Exception as exc:
                rec["error"] = repr(exc)
            records.append(rec)
    # Fetch only explicit profile links, not arbitrary search results.
    link_records = []
    for i, link in enumerate(sorted(all_links)[:20]):
        rec = {"url": link}
        raw_file = outdir / ("external_%02d.txt" % i)
        try:
            status, headers, raw = fetch(link, token="")
            body = text(raw)
            raw_file.write_text(body, encoding="utf-8")
            rec.update({"status": status, "content_type": headers.get("Content-Type", ""), "raw_file": raw_file.name, "flags": find_flags(body)})
            flags.extend(rec["flags"])
            snippets = []
            for m in re.finditer(r".{0,80}(nhnc|cucumber|flag-cucumber|chal3|writeup|github).{0,120}", body, re.I | re.S):
                snippets.append(re.sub(r"\s+", " ", html.unescape(m.group(0)))[:300])
                if len(snippets) >= 10:
                    break
            rec["snippets"] = snippets
        except Exception as exc:
            rec["error"] = repr(exc)
        link_records.append(rec)
    summary = {
        "token_source": token_source,
        "token": "<redacted:%d chars>" % len(token) if token else "",
        "records": records,
        "profile_links": sorted(all_links),
        "link_records": link_records,
        "flags": sorted(set(flags)),
    }
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "profile_links": len(summary["profile_links"])}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
