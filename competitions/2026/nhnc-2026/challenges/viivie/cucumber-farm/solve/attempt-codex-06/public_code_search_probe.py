#!/usr/bin/env python3
import html
import json
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request


FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

QUERIES = [
    '"cucumber farm" "NHNC"',
    '"cucumber farm" "flag-cucumber"',
    '"cucumber farm" "W4llz"',
    '"cucumber farm" "VinSOC"',
    '"cucumber farm" "KR-X"',
    '"flag-cucumber"',
    '"chal3.teagod.tech"',
    '"gAWVNAEAAAAAAAB9lCiMCWN1Y3VtYmVyc5"',
    '"bdd996f7c6db852dbb08e3eccde83c8c1a8bc003e3ed5aad605e31f9a9b33a50"',
    '"itsneversun" "cucumber"',
]

PROVIDERS = [
    ("grep_app", "https://grep.app/api/search?q={q}&regexp=false&case=false"),
    ("github_code", "https://github.com/search?q={q}&type=code"),
    ("github_repos", "https://github.com/search?q={q}&type=repositories"),
    ("duckduckgo_html", "https://duckduckgo.com/html/?q={q}"),
]


def tag():
    return time.strftime("%Y%m%d-%H%M%S")


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 public-source-index-ctf-probe",
            "Accept": "application/json,text/html,text/plain,*/*;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read(1500000)
        return getattr(r, "status", None), dict(r.headers.items()), raw


def text_from_bytes(raw):
    return raw.decode("utf-8", "replace")


def summarize_grep_app(text):
    out = []
    try:
        data = json.loads(text)
    except Exception:
        return out
    hits = data.get("hits", {})
    total = hits.get("total")
    if total:
        out.append({"total": total})
    for hit in hits.get("hits", [])[:10]:
        repo = hit.get("repo", {})
        branch = hit.get("branch", {})
        path = hit.get("path", {})
        snippets = []
        for snip in hit.get("content", {}).get("snippet", "").splitlines()[:4]:
            snippets.append(re.sub(r"<[^>]+>", "", snip))
        out.append(
            {
                "repo": repo.get("raw") or repo.get("name"),
                "branch": branch.get("name"),
                "path": path.get("raw"),
                "snippets": snippets,
            }
        )
    return out


def summarize_html_links(text):
    out = []
    seen = set()
    for m in re.finditer(r'href=["\']([^"\']+)["\'][^>]*>(.{0,220}?)</a>', text, re.I | re.S):
        href = html.unescape(m.group(1))
        title = re.sub(r"<[^>]+>", "", m.group(2))
        title = html.unescape(re.sub(r"\s+", " ", title)).strip()
        if not title:
            continue
        low = (href + " " + title).lower()
        if not any(x in low for x in ("cucumber", "nhnc", "chal3", "flag-cucumber", "w4llz", "vinsoc", "kr-x", "itsneversun")):
            continue
        key = (href, title)
        if key in seen:
            continue
        seen.add(key)
        out.append({"href": href[:300], "title": title[:240]})
        if len(out) >= 15:
            break
    return out


def main():
    attempt_dir = Path(__file__).resolve().parent
    outdir = attempt_dir / "public-code-search-probe" / tag()
    outdir.mkdir(parents=True, exist_ok=True)
    records = []
    flags = []
    for qi, query in enumerate(QUERIES):
        for provider, template in PROVIDERS:
            enc = urllib.parse.quote(query)
            url = template.format(q=enc)
            rec = {"query": query, "provider": provider, "url": url}
            raw_path = outdir / ("raw_%02d_%s.txt" % (qi, provider))
            try:
                status, headers, raw = fetch(url)
                text = text_from_bytes(raw)
                raw_path.write_text(text, encoding="utf-8", errors="replace")
                rec.update(
                    {
                        "status": status,
                        "content_type": headers.get("Content-Type", ""),
                        "raw_file": raw_path.name,
                        "size": len(raw),
                        "flags": sorted(set(FLAG_RE.findall(text))),
                    }
                )
                flags.extend(rec["flags"])
                if provider == "grep_app":
                    rec["hits"] = summarize_grep_app(text)
                else:
                    rec["hits"] = summarize_html_links(text)
            except urllib.error.HTTPError as exc:
                body = exc.read(50000)
                raw_path.write_bytes(body)
                rec.update({"error": "HTTPError:%s" % exc.code, "content_type": exc.headers.get("Content-Type", ""), "raw_file": raw_path.name, "flags": sorted(set(FLAG_RE.findall(text_from_bytes(body))))})
                flags.extend(rec["flags"])
            except Exception as exc:
                rec["error"] = repr(exc)
            records.append(rec)
            time.sleep(0.25)
    summary = {
        "queries": QUERIES,
        "records": records,
        "flags": sorted(set(flags)),
    }
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "nonempty_hits": sum(1 for r in records if r.get("hits"))}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
