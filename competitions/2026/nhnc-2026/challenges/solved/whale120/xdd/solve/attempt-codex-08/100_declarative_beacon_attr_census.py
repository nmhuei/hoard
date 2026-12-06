#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import urllib.parse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "100_declarative_beacon_attr_census.json"
TEXT_OUT = ROOT / "100_declarative_beacon_attr_census.out"

# Keep this attempt's local stack away from the older xdd-codex06 listener on 18080.
os.environ.setdefault("APP_PORT", "28080")
os.environ.setdefault("REVIEW_PORT", "28081")


def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {file}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


legacy48 = load("legacy48_for_100", "48_legacy_html_autorequest_fuzzer.py")


def docker_ps_name() -> bool:
    p = legacy48.run(
        ["docker", "ps", "--filter", f"name=^{legacy48.CONTAINER}$", "--format", "{{.Names}}"],
        timeout=10,
    )
    return legacy48.CONTAINER in p.stdout.splitlines()


def cleanup_container() -> None:
    legacy48.run(["docker", "rm", "-f", legacy48.CONTAINER], timeout=20)


def u(label: str) -> str:
    return f"http://127.0.0.1:9100/archive/receipt?case={urllib.parse.quote(label)}"


def cases() -> list[tuple[str, str]]:
    # Surfaces not covered by the prior private-resource matrices:
    # attribution reporting attributes, ping-only links, and metadata rels that
    # some browsers or extensions may fetch without explicit user action.
    return [
        ("img-attributionsrc", f'<img src="/assets/app.css" attributionsrc="{u("img-attributionsrc")}">'),
        ("script-attributionsrc", f'<script src="/assets/app.css" attributionsrc="{u("script-attributionsrc")}"></script>'),
        ("a-ping-autofocus", f'<a href="/" ping="{u("a-ping-autofocus")}" autofocus>p</a>'),
        ("area-ping", f'<map name="m"><area shape="default" href="/" ping="{u("area-ping")}"></map><img usemap="#m" src="/assets/app.css">'),
        ("link-pingback", f'<link rel="pingback" href="{u("link-pingback")}">'),
        ("link-webmention", f'<link rel="webmention" href="{u("link-webmention")}">'),
        ("link-preconnect", f'<link rel="preconnect" href="{u("link-preconnect")}">'),
        ("link-dns-prefetch", f'<link rel="dns-prefetch" href="{u("link-dns-prefetch")}">'),
        ("link-expect", f'<link rel="expect" href="{u("link-expect")}">'),
        ("link-compression-dictionary", f'<link rel="compression-dictionary" href="{u("link-compression-dictionary")}">'),
        ("link-canonical", f'<link rel="canonical" href="{u("link-canonical")}">'),
        ("link-author", f'<link rel="author" href="{u("link-author")}">'),
        ("link-license", f'<link rel="license" href="{u("link-license")}">'),
        ("link-me", f'<link rel="me" href="{u("link-me")}">'),
        ("link-privacy-policy", f'<link rel="privacy-policy" href="{u("link-privacy-policy")}">'),
        ("link-terms-of-service", f'<link rel="terms-of-service" href="{u("link-terms-of-service")}">'),
    ]


def main() -> int:
    preexisting = docker_ps_name()
    report: dict = {"base": legacy48.BASE, "results": []}
    rc = 0
    try:
        legacy48.ensure_stack()
        legacy48.install_private_logger()
        for label, markup in cases():
            legacy48.clear_hits()
            loc = legacy48.create_raw_note(markup, "codex100-" + label)
            ff_tail = legacy48.run_firefox(loc, timeout=4)
            hits = legacy48.read_hits()
            report["results"].append(
                {
                    "label": label,
                    "markup": markup,
                    "location": loc,
                    "hits": hits,
                    "firefox_tail": ff_tail,
                }
            )
    except Exception as exc:
        report["exception"] = {"type": type(exc).__name__, "message": str(exc)}
        rc = 1
    finally:
        report["hit_labels"] = [r["label"] for r in report.get("results", []) if r.get("hits")]
        JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
        lines = [
            "# declarative beacon/attribute census",
            f"base={legacy48.BASE}",
            f"case_count={len(report.get('results', []))}",
            f"hit_labels={json.dumps(report.get('hit_labels', []))}",
            f"exception={report.get('exception')}",
        ]
        for row in report.get("results", []):
            lines.append(f"{row['label']}: hits={row['hits']}")
        TEXT_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(TEXT_OUT.read_text())
        if not preexisting:
            cleanup_container()
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
