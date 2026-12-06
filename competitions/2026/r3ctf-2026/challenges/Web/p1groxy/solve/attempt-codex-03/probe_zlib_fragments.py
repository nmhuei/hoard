#!/usr/bin/env python3
from __future__ import annotations

import os
import re
import socket
import subprocess
import time
from pathlib import Path


ROOT = Path("/work")
SRC = ROOT / "solve" / "attempt-codex-02" / "src"
ATT = ROOT / "solve" / "attempt-codex-03"
CHUNKS = ATT / "zlib_chunks"
LOG = ATT / "zlib_fragment_probe.log"


def recv_all(port: int, payload: bytes, timeout: float = 2.0) -> bytes:
    data = bytearray()
    with socket.create_connection(("127.0.0.1", port), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(payload)
        try:
            while True:
                chunk = s.recv(65536)
                if not chunk:
                    break
                data.extend(chunk)
        except socket.timeout:
            pass
    return bytes(data)


def parse_chunked(resp: bytes) -> list[bytes]:
    body = resp.split(b"\r\n\r\n", 1)[1]
    chunks: list[bytes] = []
    pos = 0
    while True:
        end = body.find(b"\r\n", pos)
        if end < 0:
            break
        size_line = body[pos:end].split(b";", 1)[0]
        size = int(size_line, 16)
        pos = end + 2
        if size == 0:
            break
        chunks.append(body[pos:pos + size])
        pos += size + 2
    return chunks


def main() -> int:
    CHUNKS.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.setdefault("P1GROXY_LISTEN_PORT", "18080")
    env.setdefault("P1GROXY_UPSTREAM_PORT", "15081")
    proc = subprocess.Popen(
        ["./deploy/run-local.sh"],
        cwd=SRC,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        time.sleep(2)
        req = b"GET / HTTP/1.1\r\nHost: edge.local\r\nAccept: text/html\r\nConnection: close\r\n\r\n"
        direct = recv_all(15081, req)
        proxy = recv_all(18080, req)
        (ATT / "zlib_direct_home.bin").write_bytes(direct)
        (ATT / "zlib_proxy_home.bin").write_bytes(proxy)
        chunks = parse_chunked(direct)
        paths = []
        for i, chunk in enumerate(chunks):
            p = CHUNKS / f"chunk_{i:02d}.bin"
            p.write_bytes(chunk)
            paths.append(str(p))

        compile_cmd = [
            "g++", "-std=c++20", "-O0", "-g",
            "-I", str(SRC / "services/proxy/include"),
            str(ATT / "zlib_fragment_probe.cpp"),
            str(SRC / "services/proxy/src/content_coding/content_coding.cpp"),
            str(SRC / "services/proxy/vendor/zlib/adler32.c"),
            str(SRC / "services/proxy/vendor/zlib/crc32.c"),
            str(SRC / "services/proxy/vendor/zlib/infback.c"),
            str(SRC / "services/proxy/vendor/zlib/inffast.c"),
            str(SRC / "services/proxy/vendor/zlib/inflate.c"),
            str(SRC / "services/proxy/vendor/zlib/inftrees.c"),
            str(SRC / "services/proxy/vendor/zlib/zutil.c"),
            "-o", str(ATT / "zlib_fragment_probe"),
        ]
        build = subprocess.run(compile_cmd, cwd=SRC, text=True, capture_output=True)
        out = [f"direct chunks={len(chunks)} sizes={[len(c) for c in chunks]}",
               f"proxy flag-like={bool(re.search(rb'R3CTF|r3ctf|FLAG|flag', proxy))}",
               "build stdout:\n" + build.stdout,
               "build stderr:\n" + build.stderr]
        if build.returncode == 0:
            run = subprocess.run([str(ATT / "zlib_fragment_probe"), *paths], text=True, capture_output=True)
            out.append("probe stdout:\n" + run.stdout)
            out.append("probe stderr:\n" + run.stderr)
            out.append(f"probe rc={run.returncode}")
        else:
            out.append(f"build rc={build.returncode}")
        LOG.write_text("\n\n".join(out))
        print(LOG.read_text())
        return 0
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
