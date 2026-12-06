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
def compile_run(prog_lines, stdin=b"", wait=12.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    recv_until(s,time.time()+4,stop=lambda d:b"[2]" in d or b"gauntlet" in d.lower())
    s.sendall(b"1\n"+("\n".join(prog_lines)).encode()+b"\nEOF\n"+stdin)
    out=recv_until(s,time.time()+wait)
    s.close(); return out

# Program: read one line, print it with markers around it to see exact bytes.
# zm L = literal "[" ... actually just print top with fo. We add delimiter literals.
prog = [
    "zm l", "zlll",        # some marker char? '[' = chr(91) -> 91-32=59 ; group sum=59 -> 'z'*2 + 'j'? compute below
]
# Simpler: just fi then fo, wrap manually by reading repr.
prog = ["zz fi", "zz fo"]
out = compile_run(prog, b"  padded spaces  \nXyZ\nEOF\n")
print("fi/fo of '  padded spaces  ':")
print(repr(out.decode(errors="replace")))
