#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10181

infos = socket.getaddrinfo(HOST, PORT, type=socket.SOCK_STREAM)
seen = []
for fam, typ, proto, canon, sockaddr in infos:
    if sockaddr in seen:
        continue
    seen.append(sockaddr)
    t0 = time.time()
    try:
        s = socket.socket(fam, typ, proto)
        s.settimeout(8)
        s.connect(sockaddr)
        s.settimeout(8)
        try:
            data = s.recv(4096)
        except socket.timeout:
            data = b"<timeout>"
        finally:
            s.close()
        print(f"family={fam} addr={sockaddr} ms={(time.time()-t0)*1000:.1f} len={len(data)} data={data!r}")
    except Exception as exc:
        print(f"family={fam} addr={sockaddr} error={exc!r}")
