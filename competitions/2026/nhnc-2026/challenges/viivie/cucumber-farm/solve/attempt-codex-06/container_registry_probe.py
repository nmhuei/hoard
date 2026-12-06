#!/usr/bin/env python3
import json
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request


FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

SEARCH_QUERIES = [
    "cucumber-farm",
    "cucumber_farm",
    "cucumberfarm",
    "nhnc cucumber",
    "nhnc2026",
    "no-hack-no-ctf",
    "ic3dt3a",
    "teagod",
    "viivie",
]

IMAGE_REPOS = sorted(
    {
        "viivie/cucumber-farm",
        "viivie/cucumber_farm",
        "viivie/cucumberfarm",
        "ic3dt3a/cucumber-farm",
        "ic3dt3a/nhnc-cucumber-farm",
        "ic3dt3a/nhnc2026-cucumber-farm",
        "teagod/cucumber-farm",
        "nhnc/cucumber-farm",
        "nhnc2026/cucumber-farm",
        "nohacknoctf/cucumber-farm",
        "no-hack-no-ctf/cucumber-farm",
        "w4llz/cucumber-farm",
        "vinsoc/cucumber-farm",
        "kr-x/cucumber-farm",
        "krx/cucumber-farm",
    }
)

GHCR_OWNERS = ["viivie", "ic3dt3a", "teagod", "nhnc", "nhnc2026", "nohacknoctf", "no-hack-no-ctf", "w4llz", "vinsoc", "kr-x", "krx"]
IMAGE_NAMES = ["cucumber-farm", "cucumber_farm", "cucumberfarm", "nhnc-cucumber-farm", "nhnc2026-cucumber-farm"]
TAGS = ["latest", "2026"]


def stamp():
    return time.strftime("%Y%m%d-%H%M%S")


def fetch(url, headers=None, timeout=20, max_bytes=1200000):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "codex-container-registry-metadata-probe/1.0",
            "Accept": "application/json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.v2+json,*/*;q=0.8",
            **(headers or {}),
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return getattr(resp, "status", None), dict(resp.headers.items()), resp.read(max_bytes)


def as_text(raw):
    return raw.decode("utf-8", "replace")


def find_flags_text(text):
    return sorted(set(FLAG_RE.findall(text)))


def docker_token(repo):
    url = "https://auth.docker.io/token?" + urllib.parse.urlencode(
        {"service": "registry.docker.io", "scope": "repository:%s:pull" % repo}
    )
    status, headers, raw = fetch(url)
    data = json.loads(as_text(raw))
    return data.get("token") or data.get("access_token") or ""


def docker_manifest(repo, tag):
    token = docker_token(repo)
    headers = {"Authorization": "Bearer " + token} if token else {}
    url = "https://registry-1.docker.io/v2/%s/manifests/%s" % (repo, urllib.parse.quote(tag))
    return fetch(url, headers=headers)


def docker_blob(repo, digest):
    token = docker_token(repo)
    headers = {"Authorization": "Bearer " + token} if token else {}
    url = "https://registry-1.docker.io/v2/%s/blobs/%s" % (repo, urllib.parse.quote(digest, safe=":"))
    return fetch(url, headers=headers)


def ghcr_token(owner, name):
    scope = "repository:%s/%s:pull" % (owner, name)
    url = "https://ghcr.io/token?" + urllib.parse.urlencode({"scope": scope, "service": "ghcr.io"})
    try:
        status, headers, raw = fetch(url)
        data = json.loads(as_text(raw))
        return data.get("token") or ""
    except Exception:
        return ""


def ghcr_manifest(owner, name, tag):
    token = ghcr_token(owner, name)
    headers = {"Authorization": "Bearer " + token} if token else {}
    url = "https://ghcr.io/v2/%s/%s/manifests/%s" % (owner, name, urllib.parse.quote(tag))
    return fetch(url, headers=headers)


def scan_json_metadata(obj):
    hits = []

    def walk(x, path=""):
        if isinstance(x, dict):
            for k, v in x.items():
                key = ("%s.%s" % (path, k)).strip(".")
                if any(t in str(k).lower() for t in ("source", "url", "repo", "secret", "flag", "key", "label", "env")):
                    hits.append({"path": key, "value": str(v)[:500]})
                walk(v, key)
        elif isinstance(x, list):
            for i, v in enumerate(x[:50]):
                walk(v, "%s[%d]" % (path, i))
        elif isinstance(x, str):
            low = x.lower()
            if any(t in low for t in ("nhnc", "cucumber", "chal3", "flag", "secret", "github", "source", "viivie", "teagod")):
                hits.append({"path": path, "value": x[:500]})

    walk(obj)
    return hits[:80]


def main():
    attempt_dir = Path(__file__).resolve().parent
    outdir = attempt_dir / "container-registry-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    records = []
    flags = []

    for query in SEARCH_QUERIES:
        rec = {"provider": "dockerhub_search", "query": query}
        url = "https://hub.docker.com/v2/search/repositories/?" + urllib.parse.urlencode({"query": query, "page_size": "25"})
        try:
            status, headers, raw = fetch(url)
            text = as_text(raw)
            raw_file = outdir / ("dockerhub_search_%s.json" % re.sub(r"[^A-Za-z0-9]+", "_", query).strip("_"))
            raw_file.write_text(text, encoding="utf-8")
            data = json.loads(text)
            results = []
            for item in data.get("results", [])[:20]:
                row = {
                    "repo_name": item.get("repo_name"),
                    "short_description": item.get("short_description"),
                    "star_count": item.get("star_count"),
                    "pull_count": item.get("pull_count"),
                    "last_updated": item.get("last_updated"),
                }
                blob = json.dumps(row, ensure_ascii=True)
                if any(t in blob.lower() for t in ("cucumber", "nhnc", "viivie", "teagod", "ic3dt3a")):
                    results.append(row)
            rec.update({"status": status, "raw_file": raw_file.name, "count": data.get("count"), "interesting": results, "flags": find_flags_text(text)})
            flags.extend(rec["flags"])
        except urllib.error.HTTPError as exc:
            rec["error"] = "HTTPError:%s" % exc.code
            body = as_text(exc.read(50000))
            rec["flags"] = find_flags_text(body)
            flags.extend(rec["flags"])
        except Exception as exc:
            rec["error"] = repr(exc)
        records.append(rec)

    for repo in IMAGE_REPOS:
        for tag in TAGS:
            rec = {"provider": "docker_registry_manifest", "repo": repo, "tag": tag}
            try:
                status, headers, raw = docker_manifest(repo, tag)
                text = as_text(raw)
                raw_file = outdir / ("docker_%s_%s_manifest.json" % (repo.replace("/", "_"), tag))
                raw_file.write_text(text, encoding="utf-8")
                data = json.loads(text)
                rec.update({"status": status, "raw_file": raw_file.name, "mediaType": data.get("mediaType"), "flags": find_flags_text(text), "metadata_hits": scan_json_metadata(data)})
                flags.extend(rec["flags"])
                cfg = data.get("config") or {}
                digest = cfg.get("digest")
                if digest:
                    try:
                        c_status, c_headers, c_raw = docker_blob(repo, digest)
                        c_text = as_text(c_raw)
                        c_file = outdir / ("docker_%s_%s_config.json" % (repo.replace("/", "_"), tag))
                        c_file.write_text(c_text, encoding="utf-8")
                        c_data = json.loads(c_text)
                        rec["config"] = {"status": c_status, "raw_file": c_file.name, "flags": find_flags_text(c_text), "metadata_hits": scan_json_metadata(c_data)}
                        flags.extend(rec["config"]["flags"])
                    except Exception as exc:
                        rec["config_error"] = repr(exc)
            except urllib.error.HTTPError as exc:
                rec["error"] = "HTTPError:%s" % exc.code
            except Exception as exc:
                rec["error"] = repr(exc)
            records.append(rec)

    ghcr_refs = [(owner, name, tag) for owner in GHCR_OWNERS for name in IMAGE_NAMES for tag in TAGS]
    for owner, name, tag in ghcr_refs:
        rec = {"provider": "ghcr_manifest", "owner": owner, "name": name, "tag": tag}
        try:
            status, headers, raw = ghcr_manifest(owner, name, tag)
            text = as_text(raw)
            raw_file = outdir / ("ghcr_%s_%s_%s_manifest.json" % (owner, name, tag))
            raw_file.write_text(text, encoding="utf-8")
            data = json.loads(text)
            rec.update({"status": status, "raw_file": raw_file.name, "mediaType": data.get("mediaType"), "flags": find_flags_text(text), "metadata_hits": scan_json_metadata(data)})
            flags.extend(rec["flags"])
        except urllib.error.HTTPError as exc:
            rec["error"] = "HTTPError:%s" % exc.code
        except Exception as exc:
            rec["error"] = repr(exc)
        records.append(rec)

    summary = {
        "records": records,
        "flags": sorted(set(flags)),
        "interesting_records": [r for r in records if r.get("interesting") or r.get("metadata_hits") or r.get("config", {}).get("metadata_hits") or r.get("flags")],
    }
    summary_path = outdir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=True), encoding="utf-8")
    print(json.dumps({"summary": str(summary_path), "flag_count": len(summary["flags"]), "interesting_records": len(summary["interesting_records"])}, indent=2))
    for flag in summary["flags"]:
        print(flag)
    return 2 if summary["flags"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
