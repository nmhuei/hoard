#!/usr/bin/env python3
import binascii
import select
import socket
import threading
import time

import os

LISTEN = ("127.0.0.1", int(os.environ.get("TAP_LISTEN_PORT", "8080")))
TARGET = ("127.0.0.1", int(os.environ.get("TAP_TARGET_PORT", "18080")))
LOG = "/tmp/backend_tap.log"


def log(line: str) -> None:
    with open(LOG, "a", buffering=1) as f:
        f.write(line + "\n")


def dump(cid: int, direction: str, data: bytes) -> None:
    safe = data.replace(b"\r", b"\\r").replace(b"\n", b"\\n\n")
    log(f"=== {time.time():.6f} conn={cid} {direction} len={len(data)} ===")
    log(safe.decode("latin1", "replace"))
    log("HEX " + binascii.hexlify(data).decode("ascii"))


def relay(cid: int, client: socket.socket, backend: socket.socket) -> None:
    sockets = [client, backend]
    labels = {client: "VARNISH_TO_GUNICORN", backend: "GUNICORN_TO_VARNISH"}
    peers = {client: backend, backend: client}
    try:
        while True:
            readable, _, _ = select.select(sockets, [], [], 120)
            if not readable:
                log(f"=== {time.time():.6f} conn={cid} idle-timeout ===")
                return
            for src in readable:
                data = src.recv(65535)
                if not data:
                    log(f"=== {time.time():.6f} conn={cid} {labels[src]} EOF ===")
                    return
                dump(cid, labels[src], data)
                peers[src].sendall(data)
    except Exception as exc:
        log(f"=== {time.time():.6f} conn={cid} error {exc!r} ===")
    finally:
        for s in sockets:
            try:
                s.close()
            except OSError:
                pass


def main() -> None:
    log(f"=== backend tap starting listen={LISTEN} target={TARGET} ===")
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(LISTEN)
    srv.listen(64)
    cid = 0
    while True:
        client, addr = srv.accept()
        cid += 1
        backend = socket.create_connection(TARGET)
        log(f"=== {time.time():.6f} conn={cid} accept addr={addr!r} ===")
        threading.Thread(target=relay, args=(cid, client, backend), daemon=True).start()


if __name__ == "__main__":
    main()
