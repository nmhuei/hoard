#!/usr/bin/env python3
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CHAL_ROOT = ROOT.parents[1]
DIST = ROOT / "work" / "handout_copy" / "dist"
WORK = ROOT / "work"
TOKEN_HELPER = WORK / "97_tokenize.php"
OUT_JSON = ROOT / "97_php_source_lifecycle_audit.json"
OUT_TEXT = ROOT / "97_php_source_lifecycle_audit.out"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")

PHP_HELPER = r"""<?php
$out = [];
foreach (array_slice($argv, 1) as $path) {
    $src = file_get_contents($path);
    if ($src === false) {
        $out[$path] = ["error" => "read failed"];
        continue;
    }
    $tokens = token_get_all($src);
    $rows = [];
    foreach ($tokens as $tok) {
        if (is_array($tok)) {
            $rows[] = ["id" => token_name($tok[0]), "text" => $tok[1], "line" => $tok[2]];
        } else {
            $rows[] = ["id" => "CHAR", "text" => $tok, "line" => null];
        }
    }
    $out[$path] = $rows;
}
echo json_encode($out, JSON_UNESCAPED_SLASHES);
"""


CALL_RE = re.compile(r"(?<!function\s)\b([A-Za-z_][A-Za-z0-9_]*)\s*\(")
ASSIGN_RE = re.compile(r"\$([A-Za-z_][A-Za-z0-9_]*)\s*=")
HAZARD_RE = re.compile(
    r"(\$\$|extract\s*\(|parse_str\s*\(|eval\s*\(|assert\s*\(|include\s*\(|require\s*\(|"
    r"preg_replace\s*\([^)]*/e|call_user_func|Reflection|unserialize\s*\(|"
    r"create_function\s*\(|shell_exec\s*\(|system\s*\(|passthru\s*\(|proc_open\s*\()",
    re.I,
)
SUPER_RE = re.compile(r"\$_(GET|POST|REQUEST|COOKIE|SERVER|FILES|ENV)\b")


def root_rel(path: Path) -> str:
    return str(path.relative_to(CHAL_ROOT))


def sandbox_path(path: Path) -> str:
    return "/work/" + root_rel(path)


def write_helper() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    TOKEN_HELPER.write_text(PHP_HELPER, encoding="utf-8")


def tokenize_php(paths: list[Path]) -> dict:
    if not paths:
        return {}
    cmd = [
        str(SANDBOX),
        str(CHAL_ROOT),
        "php",
        sandbox_path(TOKEN_HELPER),
        *[sandbox_path(p) for p in paths],
    ]
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    if proc.returncode != 0:
        return {"_error": {"returncode": proc.returncode, "stderr": proc.stderr[-4000:]}}
    return json.loads(proc.stdout)


def source_summary(path: Path) -> dict:
    text = path.read_text("utf-8", "replace")
    lines = text.splitlines()
    calls = []
    assignments = []
    hazards = []
    superglobals = []
    headers = []
    output_ops = []

    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        for m in CALL_RE.finditer(line):
            name = m.group(1)
            if name in {"if", "for", "while", "switch", "echo", "print", "function"}:
                continue
            calls.append({"line": i, "name": name, "text": stripped[:220]})
        for m in ASSIGN_RE.finditer(line):
            assignments.append({"line": i, "var": m.group(1), "text": stripped[:220]})
        for m in HAZARD_RE.finditer(line):
            hazards.append({"line": i, "match": m.group(1), "text": stripped[:220]})
        for m in SUPER_RE.finditer(line):
            superglobals.append({"line": i, "name": "$_" + m.group(1), "text": stripped[:220]})
        if re.search(r"\bheader\s*\(", line):
            headers.append({"line": i, "text": stripped[:220]})
        if re.search(r"\b(echo|print)\b|<\?=", line):
            output_ops.append({"line": i, "text": stripped[:220]})

    return {
        "path": root_rel(path),
        "line_count": len(lines),
        "assignments": assignments,
        "calls": calls,
        "hazards": hazards,
        "superglobals": superglobals,
        "headers": headers,
        "output_ops": output_ops[:40],
    }


def call_sequence(summary: dict, names: set[str]) -> list[dict]:
    return [c for c in summary["calls"] if c["name"] in names]


def python_source_summary(path: Path) -> dict:
    text = path.read_text("utf-8", "replace")
    lines = text.splitlines()
    hits = []
    for i, line in enumerate(lines, 1):
        if re.search(r"archive/receipt|allowed_url|webdriver|firefox|requests?|urllib|subprocess|urlparse|127\.0\.0\.1|localhost|drop\.php", line, re.I):
            hits.append({"line": i, "text": line.strip()[:260]})
    return {"path": root_rel(path), "line_count": len(lines), "interesting_lines": hits}


def main() -> int:
    write_helper()
    php_paths = sorted((DIST / "app").rglob("*.php"))
    py_paths = sorted((DIST / "reviewer").rglob("*.py")) + sorted((DIST / "private_service").rglob("*.py"))
    token_data = tokenize_php(php_paths)
    php_summaries = [source_summary(p) for p in php_paths]
    py_summaries = [python_source_summary(p) for p in py_paths]

    route_sequences = {}
    key_calls = {
        "validate_note_id",
        "load_note",
        "text_field",
        "random_bytes",
        "bin2hex",
        "folio_frame",
        "page_headers",
        "header",
        "json_encode",
        "file_put_contents",
        "htmlspecialchars",
    }
    for summary in php_summaries:
        route_sequences[summary["path"]] = call_sequence(summary, key_calls)

    view = next((s for s in php_summaries if s["path"].endswith("/view.php")), None)
    common = next((s for s in php_summaries if s["path"].endswith("/common.php")), None)

    view_order = route_sequences.get(view["path"], []) if view else []
    view_names = [c["name"] for c in view_order]
    view_folio_lines = [c["line"] for c in view_order if c["name"] == "folio_frame"]
    view_nonce_lines = [c["line"] for c in view_order if c["name"] == "random_bytes"]
    view_header_lines = [c["line"] for c in view_order if c["name"] == "page_headers"]
    main_folio_line = view_folio_lines[0] if view_folio_lines else None
    main_nonce_line = view_nonce_lines[0] if view_nonce_lines else None
    main_header_line = (
        min([line for line in view_header_lines if main_folio_line is not None and line > main_folio_line], default=None)
        if view_header_lines
        else None
    )
    lifecycle_checks = {
        "view_main_nonce_line": main_nonce_line,
        "view_main_folio_frame_line": main_folio_line,
        "view_main_page_headers_nonce_line": main_header_line,
        "view_has_nonce_before_folio_frame": bool(
            main_nonce_line is not None and main_folio_line is not None and main_nonce_line < main_folio_line
        ),
        "view_calls_page_headers_after_folio_frame": bool(
            main_folio_line is not None and main_header_line is not None and main_folio_line < main_header_line
        ),
        "view_outputs_after_page_headers": bool(
            view and view["output_ops"] and main_header_line is not None and view["output_ops"][0]["line"] > main_header_line
        ),
        "any_php_dynamic_input_hazards": any(s["hazards"] for s in php_summaries),
        "any_header_calls_outside_common": any(s["headers"] for s in php_summaries if not s["path"].endswith("/common.php")),
        "any_server_side_archive_fetch_literal": any(
            "archive/receipt" in Path(s["path"]).name or any("archive/receipt" in c.get("text", "") for c in s["calls"])
            for s in php_summaries
        ),
    }

    page_headers_text = []
    if common:
        for c in common["calls"] + common["headers"]:
            if c["line"] >= 1:
                page_headers_text.append(c)

    result = {
        "approach": "PHP source/token lifecycle audit",
        "php_file_count": len(php_paths),
        "python_service_file_count": len(py_paths),
        "tokenizer_error": token_data.get("_error") if isinstance(token_data, dict) else None,
        "tokenized_php_files": sorted(token_data.keys()) if isinstance(token_data, dict) and "_error" not in token_data else [],
        "lifecycle_checks": lifecycle_checks,
        "route_sequences": route_sequences,
        "php_summaries": php_summaries,
        "python_service_summaries": py_summaries,
    }
    OUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")

    lines = [
        f"php_file_count={len(php_paths)}",
        f"python_service_file_count={len(py_paths)}",
        f"tokenizer_error={result['tokenizer_error'] is not None}",
        "lifecycle_checks=" + json.dumps(lifecycle_checks, sort_keys=True),
    ]
    for path, seq in route_sequences.items():
        compact = " -> ".join(f"{c['name']}@{c['line']}" for c in seq)
        lines.append(f"{path}: {compact}")
    hazards = [(s["path"], s["hazards"]) for s in php_summaries if s["hazards"]]
    lines.append(f"dynamic_hazard_file_count={len(hazards)}")
    OUT_TEXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
