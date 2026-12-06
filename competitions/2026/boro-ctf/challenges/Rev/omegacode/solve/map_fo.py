import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=0.8):
    for _ in range(5):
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
def lit(n):
    # base26 4-digit, a=0..z=25  (assume unsigned)
    s=""
    for i in range(4):
        s=chr(97+(n%26))+s; n//=26
    return s
def fo_of(n):
    out=run(["zm v",lit(n),"zz di","v","zz fo","ex"])
    i=out.find(b"6 | ex\n")  # after ex echo (6 lines)
    seg=out[i+len(b"6 | ex\n"):] if i>=0 else out
    return seg
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for n in range(lo,hi):
        seg=fo_of(n)
        print(n, lit(n), repr(seg))
        sys.stdout.flush()
