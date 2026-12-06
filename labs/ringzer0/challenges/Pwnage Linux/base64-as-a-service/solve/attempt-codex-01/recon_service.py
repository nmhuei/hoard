#!/usr/bin/env python3
import base64
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def recv_some(sock, timeout=1.0):
    sock.settimeout(timeout)
    chunks = []
    while True:
        try:
            data = sock.recv(4096)
        except socket.timeout:
            break
        if not data:
            break
        chunks.append(data)
        if len(data) < 4096:
            time.sleep(0.05)
    return b"".join(chunks)


def transcript(payloads):
    with socket.create_connection((HOST, PORT), timeout=5) as sock:
        out = []
        banner = recv_some(sock)
        out.append(("recv", banner))
        for payload in payloads:
            if isinstance(payload, str):
                payload = payload.encode()
            sock.sendall(payload)
            out.append(("send", payload))
            out.append(("recv", recv_some(sock)))
        return out


def show(label, payloads):
    print(f"=== {label} ===")
    try:
        for direction, data in transcript(payloads):
            print(f"{direction}: {data!r}")
    except Exception as exc:
        print(f"error: {type(exc).__name__}: {exc}")


def main():
    probes = {
        "banner-only": [],
        "newline": ["\n"],
        "short-base64": [base64.b64encode(b"hello") + b"\n"],
        "invalid-base64": [b"@@@@\n"],
        "long-a": [base64.b64encode(b"A" * 64) + b"\n"],
        "command-ish": [base64.b64encode(b"id") + b"\n"],
        "format-ish": [base64.b64encode(b"%p.%p.%p") + b"\n"],
    }
    for label, payloads in probes.items():
        show(label, payloads)


if __name__ == "__main__":
    main()
