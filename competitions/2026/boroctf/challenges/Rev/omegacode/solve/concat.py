import socket,sys,itertools,string
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=0.8):
    for _ in range(6):
        try:
            s=socket.create_connection((HOST,PORT),timeout=10); break
        except Exception:
            import time; time.sleep(1)
    else: return b""
    payload=b"1\n"+("\n".join(lines)).encode()+b"\nEOF\n"+extra_stdin
    s.sendall(payload); s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: break
            data+=d
    except socket.timeout: pass
    s.close(); return data
def after(out):
    i=out.find(b"| ex\n")
    return out[i+5:] if i>=0 else out
if __name__=="__main__":
    # two strings "AB","CD" pushed, apply op, print
    for a,b in itertools.product(string.ascii_lowercase,repeat=2):
        op=a+b
        prog=["zz fi","zz fi","zz "+op,"zz fo","ex"]
        out=after(run(prog, b"AB\nCD\n"))
        if b"Invalid" in out: continue
        print(op, repr(out))
        sys.stdout.flush()
    print("DONE")
