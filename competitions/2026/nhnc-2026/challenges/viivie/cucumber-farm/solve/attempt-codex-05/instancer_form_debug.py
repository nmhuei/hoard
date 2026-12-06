#!/usr/bin/env python3
import datetime as dt
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def fetch(url):
    req = urllib.request.Request(url, headers={"Accept": "text/html,application/json,*/*;q=0.1"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, dict(resp.headers.items()), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers.items()), e.read()


def attrs(tag):
    out = {}
    for key, q, value in re.findall(r"([A-Za-z_:][-A-Za-z0-9_:.]*)\s*=\s*(['\"])(.*?)\2", tag, flags=re.S):
        out[key.lower()] = html.unescape(value)
    return out


def main():
    base = "http://chal3.teagod.tech:8001/"
    outdir = ATTEMPT_DIR / "instancer-form-debug" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    status, headers, body = fetch(base)
    text = body.decode("utf-8", "replace")
    (outdir / "root.html").write_text(text, encoding="utf-8")
    forms = []
    for form_match in re.finditer(r"<form\b.*?</form>", text, flags=re.I | re.S):
        form_html = form_match.group(0)
        form_attrs = attrs(re.search(r"<form\b[^>]*>", form_html, flags=re.I | re.S).group(0))
        inputs = []
        for input_match in re.finditer(r"<input\b[^>]*>", form_html, flags=re.I | re.S):
            input_attrs = attrs(input_match.group(0))
            if input_attrs.get("name", "").lower() == "token":
                input_attrs["value"] = "<redacted-if-present>"
            inputs.append(input_attrs)
        buttons = [attrs(m.group(0)) for m in re.finditer(r"<button\b[^>]*>", form_html, flags=re.I | re.S)]
        forms.append({"attrs": form_attrs, "inputs": inputs, "buttons": buttons})
    scripts = []
    for m in re.finditer(r"<script\b[^>]*>(.*?)</script>", text, flags=re.I | re.S):
        snippet = re.sub(r"\s+", " ", m.group(1).strip())
        scripts.append(snippet[:2000])
    summary = {
        "base": base,
        "status": status,
        "headers": headers,
        "forms": forms,
        "script_snippets": scripts,
        "body_preview": text[:1000],
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
