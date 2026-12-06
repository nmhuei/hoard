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
def compile_run(prog_lines, stdin=b"", wait=10.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    recv_until(s,time.time()+4,stop=lambda d:b"[2]" in d or b"gauntlet" in d.lower())
    s.sendall(b"1\n"+("\n".join(prog_lines)).encode()+b"\nEOF\n"+stdin)
    out=recv_until(s,time.time()+wait)
    s.close(); return out

# Program: read a line, add 0 (force int via numval), print base26 digits.
prog=["zm z","a","zz fi","zz di","z","zz ma","zz fo","ex"]
for test in [b"hello\n", b"42\n", b"  42\n", b"42  \n", b"b\n", b"z\n", b"  abc  \n"]:
    out=compile_run(prog, test).decode(errors="replace")
    # extract the part after the code echo (after "3 | zz fi" ... actually after last "| ex")
    tail=out.split("ex\n",1)[-1] if "ex\n" in out else out
    print(f"input {test!r:20} -> tail {tail!r}")
