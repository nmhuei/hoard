#!/usr/bin/env python3
import argparse
import select
import socket
import ssl
import threading


def pump(src, dst, name):
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError as exc:
        print(f"[proxy] {name}: {exc}", flush=True)
    finally:
        try:
            dst.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def handle(client, remote_host, remote_port):
    try:
        raw = socket.create_connection((remote_host, remote_port), timeout=10)
        raw.settimeout(None)
        raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        remote = ssl.create_default_context().wrap_socket(raw, server_hostname=remote_host)
        remote.settimeout(None)
    except OSError as exc:
        print(f"[proxy] remote connect failed: {exc}", flush=True)
        client.close()
        return

    print("[proxy] connection", flush=True)
    threading.Thread(target=pump, args=(client, remote, "adb->remote"), daemon=True).start()
    pump(remote, client, "remote->adb")
    client.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("remote_host")
    ap.add_argument("remote_port", type=int)
    ap.add_argument("--listen-host", default="127.0.0.1")
    ap.add_argument("--listen-port", type=int, default=5555)
    args = ap.parse_args()

    listener = socket.create_server((args.listen_host, args.listen_port), reuse_port=True)
    listener.setblocking(False)
    print(
        f"[proxy] adb connect {args.listen_host}:{args.listen_port} -> "
        f"{args.remote_host}:{args.remote_port} (TLS)",
        flush=True,
    )
    while True:
        readable, _, _ = select.select([listener], [], [], 1.0)
        if not readable:
            continue
        client, _ = listener.accept()
        client.setblocking(True)
        client.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        threading.Thread(
            target=handle,
            args=(client, args.remote_host, args.remote_port),
            daemon=True,
        ).start()


if __name__ == "__main__":
    main()
