#!/usr/bin/env python3
from __future__ import annotations

import html
import http.client
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '28080')}"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path_or_url: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    request = urllib.request.Request(url, data=data, headers=headers or {})
    try:
        with OPENER.open(request, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(1_000_000)
    except (urllib.error.URLError, http.client.RemoteDisconnected, TimeoutError) as exc:
        return 0, {"X-Codex-Error": type(exc).__name__}, str(exc).encode()


def extract_view_fields(body: bytes) -> dict:
    text = body.decode("utf-8", "replace")
    h1 = ""
    memo = ""
    raw_h1 = ""
    raw_memo = ""
    mh = re.search(r"<h1>(.*?)</h1>", text, re.S | re.I)
    mm = re.search(r'<section class="memo">(.*?)</section>', text, re.S | re.I)
    if mh:
        raw_h1 = mh.group(1)
        h1 = html.unescape(mh.group(1))
    if mm:
        raw_memo = mm.group(1)
        memo = html.unescape(mm.group(1))
    note_region = raw_h1 + "\n" + raw_memo
    return {
        "title": re.findall(r"<title>(.*?)</title>", text, re.I | re.S)[:3],
        "raw_h1": raw_h1,
        "raw_memo": raw_memo,
        "h1_text": h1,
        "memo_text": memo,
        "note_raw_active_tag_count": len(re.findall(r"<\s*(script|img|svg|meta|iframe|object|embed|link|form)\b", note_region, re.I)),
        "note_script_count": len(re.findall(r"<script\b", note_region, re.I)),
        "body_window": text[:1200],
    }


def make_multipart(fields: list[tuple[str, bytes]], boundary: str) -> bytes:
    chunks = []
    for name, value in fields:
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode())
        chunks.append(value)
        chunks.append(b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode())
    return b"".join(chunks)


def cases() -> list[dict]:
    dangerous = b"<img src=x onerror=alert(1)>"
    long_name = b"A" * 540 + dangerous
    return [
        {
            "label": "urlencoded-normal",
            "ct": "application/x-www-form-urlencoded",
            "body": urllib.parse.urlencode({"name": "normal<Name>", "memo": "memo<Memo>", "slot": "parser-normal"}).encode(),
        },
        {
            "label": "urlencoded-duplicate-name",
            "ct": "application/x-www-form-urlencoded",
            "body": b"name=first&name=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E&memo=memo&slot=parser-dup",
        },
        {
            "label": "urlencoded-array-name",
            "ct": "application/x-www-form-urlencoded",
            "body": b"name%5B%5D=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E&memo=memo&slot=parser-array",
        },
        {
            "label": "urlencoded-nested-name",
            "ct": "application/x-www-form-urlencoded",
            "body": b"name%5Bx%5D=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E&memo=memo&slot=parser-nested",
        },
        {
            "label": "urlencoded-invalid-percent",
            "ct": "application/x-www-form-urlencoded",
            "body": b"name=%C0%BCimg%20src=x%20onerror=alert(1)%C0%BE&memo=%E0%A4%A&slot=parser-invalid",
        },
        {
            "label": "urlencoded-overlimit",
            "ct": "application/x-www-form-urlencoded",
            "body": b"name=" + urllib.parse.quote_from_bytes(long_name).encode() + b"&memo=memo&slot=parser-overlimit",
        },
        {
            "label": "multipart-normal",
            "ct": "multipart/form-data; boundary=codex08parser",
            "body": make_multipart(
                [("name", b"multi<Name>"), ("memo", b"multi<Memo>"), ("slot", b"parser-multipart")],
                "codex08parser",
            ),
        },
        {
            "label": "multipart-duplicate",
            "ct": "multipart/form-data; boundary=codex08parserdup",
            "body": make_multipart(
                [("name", b"first"), ("name", dangerous), ("memo", b"memo"), ("slot", b"parser-multipart-dup")],
                "codex08parserdup",
            ),
        },
        {
            "label": "multipart-array",
            "ct": "multipart/form-data; boundary=codex08parserarr",
            "body": make_multipart(
                [("name[]", dangerous), ("memo", b"memo"), ("slot", b"parser-multipart-array")],
                "codex08parserarr",
            ),
        },
        {
            "label": "text-plain",
            "ct": "text/plain",
            "body": b"name=<img src=x onerror=alert(1)>\r\nmemo=memo\r\nslot=parser-text",
        },
        {
            "label": "json-body",
            "ct": "application/json",
            "body": b'{"name":"<img src=x onerror=alert(1)>","memo":"memo","slot":"parser-json"}',
        },
    ]


def main() -> int:
    results = []
    for case in cases():
        status, headers, body = req("/draft.php", case["body"], {"Content-Type": case["ct"]})
        loc = headers.get("Location", "")
        row = {
            "label": case["label"],
            "content_type": case["ct"],
            "post_status": status,
            "location": loc,
        }
        if status == 303 and loc.startswith("/view.php"):
            view_status, view_headers, view_body = req(loc)
            row["view_status"] = view_status
            row["view_csp"] = view_headers.get("Content-Security-Policy", "")
            row["view"] = extract_view_fields(view_body)
        else:
            row["post_body"] = body.decode("utf-8", "replace")[:600]
        results.append(row)
    report = {
        "base": BASE,
        "results": results,
        "active_hits": [r["label"] for r in results if r.get("view", {}).get("note_raw_active_tag_count", 0)],
        "script_hits": [r["label"] for r in results if r.get("view", {}).get("note_script_count", 0)],
        "disconnects": [r["label"] for r in results if r.get("view_status") == 0],
    }
    (ROOT / "23_php_input_parser_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# php input parser probe", f"base={BASE}"]
    for row in results:
        view = row.get("view", {})
        lines.append(
            f"{row['label']}: post={row['post_status']} view={row.get('view_status')} h1={view.get('h1_text')!r} memo={view.get('memo_text')!r} note_active={view.get('note_raw_active_tag_count')}"
        )
    lines.append("active_hits=" + json.dumps(report["active_hits"]))
    lines.append("disconnects=" + json.dumps(report["disconnects"]))
    (ROOT / "23_php_input_parser_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
