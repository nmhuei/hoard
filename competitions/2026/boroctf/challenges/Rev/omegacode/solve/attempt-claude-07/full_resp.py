import socket, time
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def recv_until(s, deadline, stop=None):
    d=b""; s.settimeout(2.0)
    while time.time()<deadline:
        try: x=s.recv(8192)
        except socket.timeout:
            if stop and stop(d): break
            continue
        if not x: break
        d+=x
        if stop and stop(d): break
    return d
def gauntlet(prog_bytes, wait=40.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    recv_until(s,time.time()+4,stop=lambda d:b"[2]" in d or b"gauntlet" in d.lower())
    s.sendall(b"2\n")
    recv_until(s,time.time()+6,stop=lambda d:b"finish" in d.lower())
    s.sendall(prog_bytes)
    # capture EVERYTHING for a long window; don't early-stop, to see full verdict
    out=recv_until(s,time.time()+wait)
    s.close(); return out

# Minimal program: read all up to EOF and print nothing meaningful (deliberately wrong),
# to see what the grader emits on failure (expected vs actual?).
prog = ["zz fi","zz fo","ex"]   # echoes only first line raw, no header -> wrong
out = gauntlet(("\n".join(prog)).encode()+b"\nEOF\n", wait=40)
print("=== FULL GAUNTLET RESPONSE (wrong program) ===")
print(out.decode(errors="replace"))
print("=== repr tail ===")
print(repr(out.decode(errors="replace"))[-1500:])
