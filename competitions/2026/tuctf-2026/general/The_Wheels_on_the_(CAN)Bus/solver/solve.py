import os
import re
import socket
import sys
import time
from urllib.parse import urlparse


FRAME_RE = re.compile(
    r"^\(\d+\.\d+\)\s+([0-9A-Fa-f]{1,8})\s+\[(\d+)\]\s+([0-9A-Fa-f]{2}(?:\s+[0-9A-Fa-f]{2})*)$"
)
FLAG_RE = re.compile(r"^TUCTF\{[^}]+\}$")


def resolve_target():
    host = os.environ.get("CTF_HOST") or os.environ.get("TARGET_HOST")
    port = os.environ.get("CTF_PORT") or os.environ.get("TARGET_PORT")
    url = os.environ.get("CTF_TARGET_URL") or os.environ.get("TARGET_URL")
    if url:
        if "://" in url:
            parsed = urlparse(url)
            if parsed.hostname:
                host = host or parsed.hostname
            if parsed.port:
                port = port or str(parsed.port)
        elif ":" in url:
            h, p = url.rsplit(":", 1)
            host = host or h
            port = port or p
    if not host or not port:
        cdir = os.environ.get("CTF_CHALLENGE_DIR", "")
        for rel in ("challenge/README.md", "README.md"):
            cand = os.path.join(cdir, rel) if cdir else rel
            if os.path.isfile(cand):
                txt = open(cand, "r", encoding="utf-8", errors="replace").read()
                m = re.search(r"\bnc\s+([A-Za-z0-9._-]+)\s+(\d+)\b", txt)
                if m:
                    host = host or m.group(1)
                    port = port or m.group(2)
                    break
    return host or "chal.tuctf.com", int(port or "30004")


def connect_bench(host, port, retries=15):
    last_err = None
    for attempt in range(retries):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(4.5)
        try:
            sock.connect((host, port))
            return sock
        except OSError as exc:
            last_err = exc
            sock.close()
            if attempt + 1 < retries:
                time.sleep(0.5)
    raise RuntimeError(f"Failed to connect to {host}:{port}: {last_err}")


def read_until_prompt(sock, timeout=6.0):
    sock.settimeout(timeout)
    buf = bytearray()
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        chunk = sock.recv(4096)
        if not chunk:
            break
        buf.extend(chunk)
        if buf.endswith(b"> "):
            break
    return buf.decode("utf-8", errors="replace")


def send_cmd(sock, line, timeout=6.0):
    sock.sendall((line + "\n").encode("ascii"))
    return read_until_prompt(sock, timeout=timeout)


def parse_frames(output):
    frames = []
    for raw in output.splitlines():
        m = FRAME_RE.match(raw.strip())
        if not m:
            continue
        arb_id = int(m.group(1), 16)
        dlc = int(m.group(2))
        data = bytes(int(tok, 16) for tok in m.group(3).split())
        if len(data) == dlc:
            frames.append((arb_id, data))
    return frames


def query_uds_did(sock, req_id, did):
    resp_id = req_id + 8
    payload = bytes([0x03, 0x22, (did >> 8) & 0xFF, did & 0xFF]).ljust(8, b"\x00")
    out = send_cmd(sock, f"send {req_id:03X}#{payload.hex().upper()}")
    frames = [d for arb, d in parse_frames(out) if arb == resp_id]
    if not frames:
        raise RuntimeError(f"No UDS response from {resp_id:03X}")
    first = frames[0]
    pci = first[0] >> 4
    if pci == 0:
        ln = first[0] & 0x0F
        pdu = first[1 : 1 + ln]
    elif pci == 1:
        total_len = ((first[0] & 0x0F) << 8) | first[1]
        buf = bytearray(first[2:])
        fc = bytes([0x30, 0x00, 0x00]).ljust(8, b"\x00")
        fc_out = send_cmd(sock, f"send {req_id:03X}#{fc.hex().upper()}")
        for arb, d in parse_frames(fc_out):
            if arb == resp_id and (d[0] >> 4) == 2:
                buf.extend(d[1:])
        for _ in range(10):
            if len(buf) >= total_len:
                break
            w_out = send_cmd(sock, "wait 50")
            for arb, d in parse_frames(w_out):
                if arb == resp_id and (d[0] >> 4) == 2:
                    buf.extend(d[1:])
        pdu = bytes(buf[:total_len])
    else:
        raise RuntimeError(f"Unexpected ISO-TP PCI {pci} from {resp_id:03X}")
    if len(pdu) < 3 or pdu[0] != 0x62 or ((pdu[1] << 8) | pdu[2]) != did:
        raise RuntimeError(f"Unexpected UDS PDU: {pdu.hex()}")
    return pdu[3:]


def main():
    host, port = resolve_target()
    sock = connect_bench(host, port)
    try:
        read_until_prompt(sock)
        raw_flag = query_uds_did(sock, 0x7E3, 0xF1A0)
        flag = raw_flag.decode("ascii", errors="strict").strip("\x00 ")
        try:
            send_cmd(sock, "quit", timeout=2.0)
        except OSError:
            pass
    finally:
        sock.close()
    if not FLAG_RE.match(flag):
        raise RuntimeError(f"Invalid flag format: {flag!r}")
    print(flag)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
