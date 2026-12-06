#!/usr/bin/env python3
"""Flexible line-based client for the wait-a-minute pyjail.
Usage:
  python client.py                      # just print banner
  python client.py 'payload line'       # send one line, read reply
  python client.py -f payloads.txt      # send each line, read reply between
Handles both one-shot (eval-then-close) and REPL-style jails.
"""
import socket, sys, time

HOST, PORT = "challs.nusgreyhats.org", 36267

def recv_until_idle(s, idle=1.2, hard=8.0):
    s.setblocking(False)
    buf = b""; last = time.time(); t0 = time.time()
    while True:
        try:
            d = s.recv(4096)
            if not d:
                break
            buf += d; last = time.time()
        except BlockingIOError:
            if time.time()-last > idle: break
            if time.time()-t0 > hard: break
            time.sleep(0.05)
        except Exception:
            break
    return buf

def main():
    lines = []
    if len(sys.argv) >= 3 and sys.argv[1] == "-f":
        lines = open(sys.argv[2]).read().splitlines()
    elif len(sys.argv) >= 2:
        lines = [sys.argv[1]]
    s = socket.socket(); s.settimeout(8)
    s.connect((HOST, PORT))
    print("=== BANNER ===")
    b = recv_until_idle(s)
    sys.stdout.write(b.decode(errors="replace")); print()
    for ln in lines:
        print(f"=== SEND: {ln!r} ===")
        s.setblocking(True); s.settimeout(8)
        s.sendall((ln + "\n").encode())
        r = recv_until_idle(s)
        sys.stdout.write(r.decode(errors="replace")); print()
    s.close()

if __name__ == "__main__":
    main()
