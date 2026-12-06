#!/usr/bin/env python3
import socket
import time
from urllib.request import Request, urlopen


TARGETS = [
    ("chal1", 8000, "GET /output.txt HTTP/1.0\r\nHost: chal1\r\n\r\n"),
    ("chal2", 13412, ""),
    ("chal3", 1337, ""),
]


def tcp_probe(host, port, send_data=""):
    out = {"host": host, "port": port}
    started = time.time()
    try:
        infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        out["addrs"] = sorted({x[4][0] for x in infos})
    except Exception as e:
        out["dns_error"] = repr(e)
        return out
    try:
        with socket.create_connection((host, port), timeout=4) as s:
            s.settimeout(4)
            if send_data:
                s.sendall(send_data.encode())
            try:
                data = s.recv(256)
            except socket.timeout:
                data = b""
            out["connected"] = True
            out["recv_hex"] = data.hex()
            out["recv_text"] = data.decode("utf-8", errors="replace")
    except Exception as e:
        out["connect_error"] = repr(e)
    out["elapsed"] = round(time.time() - started, 3)
    return out


def http_host_header_probe():
    # A small check for accidental virtual-host exposure on the public chal4 host.
    out = []
    for host in ["chal1", "chal1:8000"]:
        req = Request("http://chal4.teagod.tech:6767/output.txt", headers={"Host": host, "User-Agent": "attempt10-direct-reach"})
        try:
            with urlopen(req, timeout=5) as r:
                data = r.read(160)
                out.append((host, r.status, r.headers.get("content-type", ""), data[:80].decode(errors="replace")))
        except Exception as e:
            out.append((host, "ERR", "", repr(e)))
    return out


def main():
    print("DIRECT10_TCP")
    for host, port, send_data in TARGETS:
        print(tcp_probe(host, port, send_data))
    print("DIRECT10_VHOST")
    for row in http_host_header_probe():
        print(row)


if __name__ == "__main__":
    main()
