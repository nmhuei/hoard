#!/usr/bin/env python3
import socket
import urllib.error
import urllib.request


def probe_http():
    try:
        with urllib.request.urlopen("http://chal1:8000/output.txt", timeout=8) as r:
            body = r.read(200).decode("utf-8", errors="replace")
            print("chal1 HTTP OK", r.status, body[:200])
    except Exception as e:
        print("chal1 HTTP ERROR", type(e).__name__, e)


def probe_tcp(host, port):
    try:
        with socket.create_connection((host, port), timeout=8) as s:
            s.settimeout(4)
            try:
                data = s.recv(512)
            except socket.timeout:
                data = b""
            print(f"{host}:{port} TCP OK initial={data!r}")
    except Exception as e:
        print(f"{host}:{port} TCP ERROR {type(e).__name__} {e}")


def main():
    for host in ["chal1", "chal2", "chal3"]:
        try:
            print(host, socket.getaddrinfo(host, None)[0][4][0])
        except Exception as e:
            print(host, "DNS ERROR", type(e).__name__, e)
    probe_http()
    probe_tcp("chal2", 13412)
    probe_tcp("chal3", 1337)


if __name__ == "__main__":
    main()
