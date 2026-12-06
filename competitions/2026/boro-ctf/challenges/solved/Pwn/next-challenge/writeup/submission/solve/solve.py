#!/usr/bin/env python3
import socket, time, re

HOST, PORT = "thww9zyp6ygt.boroctf.com", 19350

def rd(s):
    time.sleep(0.6); out=b""; s.settimeout(3)
    try:
        while True:
            d=s.recv(4096)
            if not d: break
            out+=d
    except Exception:
        pass
    return out

s=socket.socket(); s.settimeout(8)
s.connect((HOST,PORT))
print(rd(s).decode(errors="replace"))
s.sendall(b"flag\n"); print(rd(s).decode(errors="replace"))
s.sendall(b"y\n"); r=rd(s)
print(r.decode(errors="replace"))
m=re.search(rb"boroCTF\{[^}]*\}", r)
print("FLAG:", m.group().decode() if m else "NONE")
s.close()
