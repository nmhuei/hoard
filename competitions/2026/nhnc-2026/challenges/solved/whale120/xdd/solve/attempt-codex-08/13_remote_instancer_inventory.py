#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import ssl
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = "https://nhnc-whale.whale-tw.com/"
CTX = ssl.create_default_context()


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.forms: list[dict] = []
        self.scripts: list[dict] = []
        self.links: list[dict] = []
        self.buttons: list[dict] = []
        self.current_script: dict | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k.lower(): v or "" for k, v in attrs}
        if tag == "form":
            self.forms.append(d)
        elif tag == "script":
            item = {"attrs": d, "body_prefix": "", "body_len": 0}
            self.scripts.append(item)
            self.current_script = item
        elif tag == "link" or tag == "a":
            self.links.append({"tag": tag, "attrs": d})
        elif tag == "button":
            self.buttons.append(d)

    def handle_data(self, data: str) -> None:
        if self.current_script is not None:
            self.current_script["body_len"] += len(data)
            if len(self.current_script["body_prefix"]) < 1000:
                self.current_script["body_prefix"] += data[: 1000 - len(self.current_script["body_prefix"])]

    def handle_endtag(self, tag: str) -> None:
        if tag == "script":
            self.current_script = None


def fetch(url: str) -> tuple[int, dict, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "codex08-instancer-inventory"})
    with urllib.request.urlopen(req, context=CTX, timeout=12) as res:
        return res.status, dict(res.headers), res.read(1_000_000)


def same_origin_url(ref: str) -> str | None:
    if not ref:
        return None
    url = urllib.parse.urljoin(BASE, ref)
    b = urllib.parse.urlparse(BASE)
    p = urllib.parse.urlparse(url)
    if (p.scheme, p.netloc) == (b.scheme, b.netloc):
        return url
    return None


def main() -> int:
    status, headers, body = fetch(BASE)
    text = body.decode("utf-8", "replace")
    parser = LinkParser()
    parser.feed(text)
    script_fetches = sorted(set(re.findall(r"""['"]((?:/|https://nhnc-whale\.whale-tw\.com/)[^'"]{1,180})['"]""", text)))
    api_words = sorted(set(re.findall(r"\b(?:start|stop|instance|status|token|challenge|health|api)[-/\w.]*", text, re.I)))

    fetched_assets = []
    for script in parser.scripts:
        src = script["attrs"].get("src", "")
        url = same_origin_url(src)
        if not url:
            continue
        try:
            s, h, b = fetch(url)
            asset_text = b.decode("utf-8", "replace")
            fetched_assets.append(
                {
                    "url": url,
                    "status": s,
                    "content_type": h.get("Content-Type", ""),
                    "len": len(b),
                    "api_like_strings": sorted(set(re.findall(r"""['"]((?:/api|/instance|/start|/stop|/status)[^'"]*)['"]""", asset_text)))[:50],
                    "body_prefix": asset_text[:1200],
                }
            )
        except Exception as e:
            fetched_assets.append({"url": url, "error": type(e).__name__ + ":" + str(e)})

    report = {
        "base": BASE,
        "status": status,
        "headers": headers,
        "title": re.findall(r"<title>(.*?)</title>", text, re.I | re.S)[:5],
        "forms": parser.forms,
        "buttons": parser.buttons,
        "links": parser.links[:100],
        "scripts": parser.scripts,
        "script_fetches": script_fetches[:100],
        "api_words": api_words[:100],
        "fetched_assets": fetched_assets,
        "body_prefix": text[:4000],
        "instance_url_candidates": sorted(set(re.findall(r"https?://[A-Za-z0-9_.:-]+(?:/[-/?#=&%.\w]*)?", text)))[:50],
        "note": "Read-only inventory only; no form submission or instance-start action performed.",
    }
    (ROOT / "13_remote_instancer_inventory.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# remote instancer inventory",
        f"status={status}",
        f"title={report['title']}",
        f"forms={len(parser.forms)}",
        f"scripts={len(parser.scripts)}",
        f"links={len(parser.links)}",
        f"buttons={len(parser.buttons)}",
        f"script_fetches={script_fetches[:20]}",
        f"api_words={api_words[:30]}",
        f"instance_url_candidates={report['instance_url_candidates'][:10]}",
        report["note"],
    ]
    (ROOT / "13_remote_instancer_inventory.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
