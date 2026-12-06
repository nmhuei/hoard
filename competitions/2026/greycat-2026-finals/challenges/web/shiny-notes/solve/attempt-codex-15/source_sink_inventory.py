#!/usr/bin/env python3
from __future__ import annotations

import ast
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "handout" / "dist-shiny-notes" / "app.py"
TEMPLATES = ROOT / "handout" / "dist-shiny-notes" / "templates"


def line_no(text: str, needle: str) -> int:
    idx = text.find(needle)
    if idx < 0:
        return -1
    return text[:idx].count("\n") + 1


def routes() -> list[dict[str, object]]:
    tree = ast.parse(APP.read_text())
    out: list[dict[str, object]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef):
            continue
        decorators = []
        for dec in node.decorator_list:
            if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute):
                if dec.func.attr == "route" and dec.args and isinstance(dec.args[0], ast.Constant):
                    methods = ["GET"]
                    for kw in dec.keywords:
                        if kw.arg == "methods" and isinstance(kw.value, ast.List):
                            methods = [elt.value for elt in kw.value.elts if isinstance(elt, ast.Constant)]
                    decorators.append({"path": dec.args[0].value, "methods": methods})
        if not decorators:
            continue
        renders: list[str] = []
        redirects: list[str] = []
        sql: list[str] = []
        flashes: list[str] = []
        for inner in ast.walk(node):
            if isinstance(inner, ast.Call) and isinstance(inner.func, ast.Name):
                if inner.func.id == "render_template" and inner.args and isinstance(inner.args[0], ast.Constant):
                    renders.append(inner.args[0].value)
                if inner.func.id == "redirect":
                    redirects.append(ast.unparse(inner))
                if inner.func.id == "flash" and inner.args and isinstance(inner.args[0], ast.Constant):
                    flashes.append(inner.args[0].value)
            if isinstance(inner, ast.Call) and isinstance(inner.func, ast.Attribute) and inner.func.attr == "execute":
                if inner.args and isinstance(inner.args[0], ast.Constant):
                    sql.append(inner.args[0].value)
        out.append(
            {
                "function": node.name,
                "line": node.lineno,
                "routes": decorators,
                "renders": renders,
                "redirects": redirects,
                "flash_constants": flashes,
                "sql": sql,
            }
        )
    return out


def template_sinks() -> list[dict[str, object]]:
    sinks: list[dict[str, object]] = []
    for path in sorted(TEMPLATES.glob("*.html")):
        text = path.read_text()
        for m in re.finditer(r"\{\{\s*(.*?)\s*\}\}", text):
            expr = m.group(1)
            filters = [part.strip() for part in expr.split("|")[1:]]
            first = expr.split("|", 1)[0].strip()
            line = text[: m.start()].count("\n") + 1
            before = text[max(0, m.start() - 80) : m.start()]
            after = text[m.end() : min(len(text), m.end() + 80)]
            if "<script" in text[: m.start()].split("\n")[-20:]:
                context = "script"
            elif re.search(r"=\s*['\"]?$", before):
                context = "attribute"
            else:
                context = "html_text_or_markup"
            sinks.append(
                {
                    "template": path.name,
                    "line": line,
                    "expr": expr,
                    "source": first,
                    "filters": filters,
                    "context_guess": context,
                    "snippet": (before + "{{ " + expr + " }}" + after).strip().replace("\n", "\\n"),
                }
            )
    return sinks


def client_dom_sinks() -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for path in sorted(TEMPLATES.glob("*.html")):
        text = path.read_text()
        for needle in ["innerHTML", "document.write", "eval(", "location.", "postMessage", "JSON.parse"]:
            if needle in text:
                out.append({"template": path.name, "line": line_no(text, needle), "needle": needle})
    return out


def main() -> None:
    print(
        json.dumps(
            {
                "routes": routes(),
                "template_sinks": template_sinks(),
                "client_dom_sinks": client_dom_sinks(),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
