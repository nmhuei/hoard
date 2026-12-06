#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "work" / "handout_copy" / "dist"
IMAGE = "xdd-codex08"
OUT_JSON = ROOT / "102_runtime_version_module_audit.json"
OUT_TEXT = ROOT / "102_runtime_version_module_audit.out"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=timeout)


def ensure_image() -> dict:
    inspect = run(["docker", "image", "inspect", IMAGE], timeout=20)
    if inspect.returncode == 0:
        return {"image_present": True, "build_ran": False}
    build = run([str(SANDBOX), "--build", str(DIST), "-t", IMAGE], timeout=240)
    return {
        "image_present": build.returncode == 0,
        "build_ran": True,
        "build_returncode": build.returncode,
        "build_stdout_tail": build.stdout[-3000:],
        "build_stderr_tail": build.stderr[-3000:],
    }


def docker_probe() -> dict:
    script = r"""
set -e
echo '--- firefox ---'
(firefox-esr --version || true) 2>&1
echo '--- php-version ---'
php -v 2>&1 || true
echo '--- php-modules ---'
php -m 2>&1 || true
echo '--- php-selected-ini ---'
php -i 2>/dev/null | grep -Ei '^(display_errors|html_errors|error_reporting|log_errors|variables_order|request_order|post_max_size|max_input_vars|memory_limit|opcache.enable|opcache.jit|disable_functions|extension_dir|Loaded Configuration File|Scan this dir)' || true
echo '--- apache-version ---'
(apache2 -v || apache2ctl -v || true) 2>&1
echo '--- apache-modules ---'
(apache2ctl -M || true) 2>&1
echo '--- supervisor-conf ---'
sed -n '1,220p' /etc/supervisor/conf.d/folio.conf 2>/dev/null || true
echo '--- apache-conf ---'
sed -n '1,220p' /etc/apache2/sites-available/000-default.conf 2>/dev/null || true
echo '--- folio-extension ---'
php --ri folio 2>&1 || true
"""
    proc = run(
        [
            "docker",
            "run",
            "--rm",
            "--platform",
            "linux/amd64",
            "--entrypoint",
            "bash",
            IMAGE,
            "-lc",
            script,
        ],
        timeout=120,
    )
    return {"returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}


def section(text: str, name: str) -> str:
    marker = f"--- {name} ---"
    start = text.find(marker)
    if start < 0:
        return ""
    start += len(marker)
    next_match = re.search(r"\n--- .*? ---", text[start:])
    end = start + next_match.start() if next_match else len(text)
    return text[start:end].strip()


def main() -> int:
    image = ensure_image()
    probe = docker_probe() if image.get("image_present") else {"returncode": -1, "stdout": "", "stderr": "image missing"}
    stdout = probe.get("stdout", "")
    apache_modules = section(stdout, "apache-modules").splitlines()
    php_modules = section(stdout, "php-modules").splitlines()
    php_ini = section(stdout, "php-selected-ini").splitlines()
    apache_conf = section(stdout, "apache-conf")
    supervisor_conf = section(stdout, "supervisor-conf")

    enabled_apache_modules = sorted(
        set(re.sub(r"\s*\(.*?\)", "", line).strip() for line in apache_modules if "_module" in line)
    )
    risky_modules = [
        m for m in enabled_apache_modules
        if any(token in m for token in ["proxy", "rewrite", "cgi", "include", "status", "info", "userdir", "dav"])
    ]
    firefox_lines = [line for line in section(stdout, "firefox").splitlines() if line.strip()]
    firefox_version_line = next((line for line in firefox_lines if "Firefox" in line), firefox_lines[0] if firefox_lines else "")
    status_location_configured = bool(re.search(r"<Location\s+['\"]?/server-status|SetHandler\s+server-status", apache_conf, re.I))
    result = {
        "approach": "Dockerized runtime version/module audit",
        "image": image,
        "probe_returncode": probe.get("returncode"),
        "firefox": section(stdout, "firefox"),
        "firefox_version_line": firefox_version_line,
        "php_version": section(stdout, "php-version"),
        "php_selected_ini": php_ini,
        "php_has_folio": "folio" in [line.strip() for line in php_modules],
        "php_modules": php_modules,
        "apache_version": section(stdout, "apache-version"),
        "apache_enabled_modules": enabled_apache_modules,
        "apache_risky_module_candidates": risky_modules,
        "apache_status_location_configured": status_location_configured,
        "apache_conf_contains_proxy_alias": bool(re.search(r"\b(ProxyPass|Alias|RewriteRule|ScriptAlias)\b", apache_conf, re.I)),
        "apache_conf": apache_conf,
        "supervisor_conf": supervisor_conf,
        "folio_ri": section(stdout, "folio-extension"),
        "stderr_tail": probe.get("stderr", "")[-4000:],
        "raw_stdout_tail": stdout[-8000:],
    }
    OUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "# runtime version/module audit",
        f"image_present={image.get('image_present')} build_ran={image.get('build_ran')}",
        f"probe_returncode={probe.get('returncode')}",
        f"firefox={result['firefox_version_line']}",
        f"php_version={result['php_version'].splitlines()[0] if result['php_version'] else ''}",
        f"php_has_folio={result['php_has_folio']}",
        f"apache_version={result['apache_version'].splitlines()[0] if result['apache_version'] else ''}",
        f"apache_risky_module_candidates={result['apache_risky_module_candidates']}",
        f"apache_status_location_configured={result['apache_status_location_configured']}",
        f"apache_conf_contains_proxy_alias={result['apache_conf_contains_proxy_alias']}",
        "php_selected_ini=" + json.dumps(php_ini),
    ]
    OUT_TEXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT_TEXT.read_text())
    return 0 if probe.get("returncode") == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
