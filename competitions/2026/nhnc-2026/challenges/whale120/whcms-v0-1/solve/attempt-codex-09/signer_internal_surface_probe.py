#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "signer_internal_surface_probe"
RUNTIME = OUT / "runtime"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = "whcms-codex09-signer-surface"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=timeout)


def free_port() -> int:
    return 0


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def prepare() -> str:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    for source_rel in ["config/uov_meta.json", "config/uov_public.bin", "run/uov_private.json", "run/signer_secret"]:
        dst = RUNTIME / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)
    (OUT / "http_probe.pl").write_text(
        r'''use strict;
use warnings;
use IO::Socket::INET;
my $method = $ENV{"REQ_METHOD"} // "GET";
my $path = $ENV{"REQ_PATH"} // "/";
my $body = $ENV{"REQ_BODY"} // "";
my $secret = $ENV{"REQ_SECRET"} // "";
my $sock = IO::Socket::INET->new(
  PeerAddr => "127.0.0.1",
  PeerPort => 9100,
  Proto => "tcp",
  Timeout => 5,
);
if (!$sock) {
  print "CLIENT_ERROR connect $!\n";
  exit 2;
}
my $req = "$method $path HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nConnection: close\r\n";
if (length($secret)) {
  $req .= "x-whcms-internal: $secret\r\n";
}
if (length($body)) {
  $req .= "Content-Type: application/json\r\n";
  $req .= "Content-Length: " . length($body) . "\r\n";
}
$req .= "\r\n";
$req .= $body;
print $sock $req;
shutdown($sock, 1);
local $/;
my $resp = <$sock>;
print $resp if defined $resp;
close($sock);
''',
        encoding="utf-8",
    )
    return (RUNTIME / "run" / "signer_secret").read_text().strip()


def start_signer() -> subprocess.Popen:
    script = f"""
set -euo pipefail
export APP_ROOT=/app
export DATA_DIR=/app/data
export CONFIG_DIR=/app/config
export LOG_DIR=/app/logs
export UPLOAD_DIR=/app/uploads
export DB_PATH=/app/data/whcms.sqlite
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export SIGNER_URL=http://127.0.0.1:9100
export HTTP_PORT=3000
export SIGNER_PORT=9100
export WS_SOCKET_PATH=/run/whcms/whws.sock
mkdir -p /app/config /run/whcms
chown -R whcms:whcms /app/config /run/whcms
gosu whcms /app/bin/whcms-signer >/work/{rel(OUT / 'signer.stdout')} 2>/work/{rel(OUT / 'signer.stderr')}
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        NAME,
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'run'}:/run/whcms",
        "--platform",
        "linux/amd64",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    return subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"), env=docker_env())


def http_inside(method: str, path: str, body: str | None = None, secret: str = "") -> dict:
    cmd = [
        "docker",
        "exec",
        "-e",
        f"REQ_METHOD={method}",
        "-e",
        f"REQ_PATH={path}",
        "-e",
        f"REQ_BODY={body or ''}",
        "-e",
        f"REQ_SECRET={secret}",
        NAME,
        "perl",
        f"/work/{rel(OUT / 'http_probe.pl')}",
    ]
    cp = run(cmd, timeout=15)
    raw = cp.stdout
    if cp.returncode != 0:
        return {"error": f"client_rc={cp.returncode}", "stdout": raw, "stderr": cp.stderr}
    if raw.startswith("CLIENT_ERROR"):
        return {"error": raw.strip()}
    norm = raw.replace("\r\n", "\n")
    head, _, resp_body = norm.partition("\n\n")
    if not head:
        return {"error": "empty_response", "body": raw}
    first = head.splitlines()[0] if head.splitlines() else ""
    parts = first.split()
    status = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else None
    return {"status": status, "status_line": first, "headers_raw": head, "body": resp_body}


def wait_ready(proc: subprocess.Popen) -> None:
    deadline = time.time() + 45
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"signer exited early rc={proc.returncode}")
        stdout_path = OUT / "signer.stdout"
        if stdout_path.exists() and "signer listening" in stdout_path.read_text(errors="replace"):
            return
        time.sleep(0.25)
    raise RuntimeError("signer not ready")


def main() -> int:
    secret = prepare()
    proc = start_signer()
    try:
        wait_ready(proc)
        paths = ["/", "/health", "/debug", "/debug/routes", "/public-key", "/sign-token", "/api/sign-token", "/readflag", "/flag", "/flag.txt"]
        cases = []
        for path in paths:
            cases.append({"label": f"GET {path}", "response": http_inside("GET", path)})
            body = '{"username":"whale","role":"admin"}'
            cases.append({"label": f"POST {path} no-secret", "response": http_inside("POST", path, body)})
            cases.append(
                {
                    "label": f"POST {path} valid-secret",
                    "response": http_inside("POST", path, body, secret),
                }
            )
        flag_like = []
        for c in cases:
            b = c["response"].get("body", "")
            if "NHNC{" in b or "flag{" in b.lower() or "/flag.txt" in b or "readflag" in b.lower():
                flag_like.append(c["label"])
        summary = {
            "case_count": len(cases),
            "flag_like_labels": flag_like,
            "statuses": {c["label"]: c["response"].get("status", c["response"].get("error")) for c in cases},
            "sign_token_valid_sample": next((c["response"] for c in cases if c["label"] == "POST /sign-token valid-secret"), {}),
        }
        report = {"summary": summary, "cases": cases}
        (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
