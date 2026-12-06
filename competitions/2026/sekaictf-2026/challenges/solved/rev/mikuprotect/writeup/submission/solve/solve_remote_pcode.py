#!/usr/bin/env python3
from __future__ import annotations

import argparse
import ast
import hashlib
import pathlib
import re
import socket
import subprocess
import time

from pcode_rotor_patch_generic import patch_sample


HOST = "mikuprotect.chals.sekai.team"
PORT = 1337
OUT = pathlib.Path(__file__).resolve().parent
POW_BIN = pathlib.Path("/tmp/redpwnpow")


class BufferedSocket:
    def __init__(self, sock: socket.socket):
        self.sock = sock
        self.buf = bytearray()
        self.transcript = bytearray()

    def recv_more(self) -> None:
        data = self.sock.recv(65536)
        if not data:
            raise EOFError("socket closed")
        self.buf += data
        self.transcript += data

    def until(self, marker: bytes, timeout: float = 60.0) -> bytes:
        end = time.time() + timeout
        old = self.sock.gettimeout()
        self.sock.settimeout(0.5)
        try:
            while marker not in self.buf:
                if time.time() > end:
                    raise TimeoutError(marker)
                try:
                    self.recv_more()
                except socket.timeout:
                    pass
            idx = self.buf.index(marker) + len(marker)
            out = bytes(self.buf[:idx])
            del self.buf[:idx]
            return out
        finally:
            self.sock.settimeout(old)

    def exact(self, n: int) -> bytes:
        while len(self.buf) < n:
            self.recv_more()
        out = bytes(self.buf[:n])
        del self.buf[:n]
        return out

    def drain(self, idle: float = 1.0, total: float = 30.0) -> bytes:
        old = self.sock.gettimeout()
        self.sock.settimeout(0.2)
        start = last = time.time()
        try:
            while time.time() - start < total:
                try:
                    data = self.sock.recv(65536)
                except socket.timeout:
                    if time.time() - last >= idle:
                        break
                    continue
                if not data:
                    break
                self.buf += data
                self.transcript += data
                last = time.time()
            out = bytes(self.buf)
            self.buf.clear()
            return out
        finally:
            self.sock.settimeout(old)


def prefetch_pow() -> None:
    if POW_BIN.exists():
        return
    subprocess.check_call(
        [
            "curl",
            "-sSfL",
            "-o",
            str(POW_BIN),
            "https://github.com/redpwn/pow/releases/download/v0.1.2/redpwnpow-linux-amd64",
        ],
        timeout=60,
    )
    POW_BIN.chmod(0o700)


def parse_target(prompt: bytes) -> bytes:
    match = re.search(rb"target=(b(?:'[^']*'|\"[^\"]*\"))", prompt)
    if not match:
        raise ValueError(f"target not found in {prompt!r}")
    value = ast.literal_eval(match.group(1).decode("ascii"))
    if not isinstance(value, bytes):
        raise ValueError(f"target was not bytes: {value!r}")
    return value


def parse_hint(prompt: bytes) -> str:
    text = prompt.decode("utf-8", "replace")
    match = re.search(
        r"hint:\s*set rotors\s+a=0x[0-9a-fA-F]+\s+b=0x[0-9a-fA-F]+\s+c=0x[0-9a-fA-F]+\s+d=0x[0-9a-fA-F]+",
        text,
    )
    if not match:
        raise ValueError(f"hint not found in {text!r}")
    return match.group(0)


def solve(prefix: str, rounds: int = 10) -> str:
    prefetch_pow()
    sock = socket.create_connection((HOST, PORT), timeout=10)
    sock.settimeout(10)
    bs = BufferedSocket(sock)
    banner = bs.until(b"solution: ", timeout=30)
    challenge_match = re.search(rb"sh -s ([^\s]+)", banner)
    if not challenge_match:
        raise RuntimeError(f"pow challenge missing from {banner!r}")
    challenge = challenge_match.group(1).decode()
    pow_solution = subprocess.check_output([str(POW_BIN), challenge], text=True, timeout=30).strip()
    sock.sendall(pow_solution.encode() + b"\n")
    print("pow ok", flush=True)

    for rnd in range(1, rounds + 1):
        header = bs.until(b"sample_raw:\n", timeout=90)
        htxt = header.decode("utf-8", "replace")
        size = int(re.search(r"sample_size=(\d+)", htxt).group(1))
        expected_sha = re.search(r"sample_sha256=([0-9a-f]+)", htxt).group(1)
        sample = bs.exact(size)
        got_sha = hashlib.sha256(sample).hexdigest()
        if got_sha != expected_sha:
            raise ValueError(f"sha mismatch round {rnd}: {got_sha} != {expected_sha}")
        prompt = bs.until(b"bytes):\n", timeout=20)
        target = parse_target(prompt)
        hint = parse_hint(prompt)
        sample_path = OUT / f"{prefix}_round_{rnd:02d}.exe"
        patched_path = OUT / f"{prefix}_round_{rnd:02d}.pcode.exe"
        sample_path.write_bytes(sample)
        _blob, notes = patch_sample(sample_path, patched_path, hint, target)
        patched = patched_path.read_bytes()
        if len(patched) != size:
            raise ValueError(f"patched size changed round {rnd}: {len(patched)} != {size}")
        (OUT / f"{prefix}_round_{rnd:02d}.notes.txt").write_text("\n".join(notes) + "\n")
        print(
            f"round {rnd:02d}: size={size} sha={expected_sha[:12]} "
            f"target={target!r} patched_sha={hashlib.sha256(patched).hexdigest()[:12]}",
            flush=True,
        )
        sock.sendall(patched)

    tail = bs.drain(idle=20.0, total=180.0)
    transcript = bytes(bs.transcript) + tail
    (OUT / f"{prefix}_remote_transcript.bin").write_bytes(transcript)
    print(f"final drain bytes={len(tail)}", flush=True)
    print(tail.decode("utf-8", "replace"), flush=True)
    match = re.search(rb"SEKAI\{[^}]+\}", transcript)
    if not match:
        raise RuntimeError("flag not found in transcript")
    flag = match.group(0).decode()
    (OUT / f"{prefix}_flag.txt").write_text(flag + "\n")
    print(f"FLAG {flag}", flush=True)
    return flag


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="pcode_live")
    ap.add_argument("--rounds", type=int, default=10)
    args = ap.parse_args()
    solve(args.prefix, args.rounds)


if __name__ == "__main__":
    main()
