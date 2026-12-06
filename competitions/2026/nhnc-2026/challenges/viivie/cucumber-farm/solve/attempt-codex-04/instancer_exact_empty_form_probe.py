#!/usr/bin/env python3
"""Replay the instancer form exactly with an empty token, no guessing."""
from __future__ import annotations

import html
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "instancer-exact-empty-output"
BASE = "http://chal3.teagod.tech:8001/"


def request(opener, method: str, url: str, data: dict[str, str] | None = None) -> tuple[dict, str]:
    body = None
    headers = {"User-Agent": "codex-cucumber-instancer-exact-empty/1.0", "Accept": "*/*"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    status = None
    final_url = url
    raw = b""
    err = ""
    try:
        with opener.open(req, timeout=15) as resp:
            status = resp.status
            final_url = resp.geturl()
            raw = resp.read(300_000)
    except urllib.error.HTTPError as exc:
        status = exc.code
        final_url = exc.geturl()
        raw = exc.read(300_000)
        err = f"HTTPError:{exc.code}"
    except Exception as exc:
        err = repr(exc)
    text = raw.decode("utf-8", "replace")
    return {"url": url, "final_url": final_url, "status": status, "length": len(raw), "error": err, "preview": text[:500]}, text


def parse_form(text: str) -> tuple[str, str, dict[str, str]]:
    form = re.search(r"<form\b(?P<attrs>.*?)>(?P<body>.*?)</form>", text, flags=re.I | re.S)
    if not form:
        raise SystemExit("no form found")
    attrs = form.group("attrs")
    action = re.search(r'action=["\']?([^"\' >]+)', attrs, re.I)
    method = re.search(r'method=["\']?([^"\' >]+)', attrs, re.I)
    fields: dict[str, str] = {}
    for raw in re.findall(r"<input\b([^>]+)>", form.group("body"), flags=re.I | re.S):
        name = re.search(r'name=["\']?([^"\' >]+)', raw, re.I)
        value = re.search(r'value=["\']?([^"\'>]*)', raw, re.I)
        if name:
            fields[html.unescape(name.group(1))] = html.unescape(value.group(1)) if value else ""
    return (
        html.unescape(action.group(1)) if action else "/",
        html.unescape(method.group(1)).upper() if method else "GET",
        fields,
    )


def main() -> int:
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    root_row, root_text = request(opener, "GET", BASE)
    action, method, fields = parse_form(root_text)
    fields["token"] = ""
    create_url = urllib.parse.urljoin(BASE, action)
    create_row, create_text = request(opener, method, create_url, fields)
    urls = sorted(set(re.findall(r"http://[A-Za-z0-9_.-]*chal3\.teagod\.tech:8001/?", create_text)))
    summary = {
        "root": root_row,
        "form": {"action": action, "method": method, "fields_without_values": sorted(fields.keys())},
        "create": create_row,
        "candidate_urls": urls,
        "create_preview": create_text[:500],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# instancer_exact_empty_form_probe",
        "",
        f"form_action: `{action}`",
        f"form_method: `{method}`",
        f"fields: `{sorted(fields.keys())}`",
        f"create_status: {create_row['status']}",
        f"candidate_urls: `{urls}`",
        f"preview: `{create_text[:160].replace('`', '')}`",
    ]
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if urls else 2


if __name__ == "__main__":
    raise SystemExit(main())
