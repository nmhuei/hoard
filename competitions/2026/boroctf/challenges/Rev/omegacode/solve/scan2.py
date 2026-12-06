import socket, string, sys, itertools
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=0.9):
    for attempt in range(5):
        try:
            s=socket.create_connection((HOST,PORT),timeout=10)
            break
        except Exception:
            import time as _t; _t.sleep(1.0)
    else:
        return b""
    payload=b"1\n"+("\n".join(lines)).encode()+b"\nEOF\n"+extra_stdin
    s.sendall(payload); s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: break
            data+=d
    except socket.timeout: pass
    s.close()
    return data
def tail(out):
    out=out.decode("latin1")
    i=out.find("YOUR CODE")
    seg=out[i:]
    # strip source echo: find last line starting with "N | " then take after the final echoed src line
    return seg
KNOWN={"di","do","ma","mm","eq","fo","dp","ex","zz","zm"}
if __name__=="__main__":
    mode=sys.argv[1]
    # push value 124 into var v then apply op
    # 124 base26 = aaes : 124=4*26+20 -> a a e(4) u(20)? 20->'u'. digits a a e u
    # lit chars: a=0..z=25 ; 124 = 0,0,4,20 -> 'aaeu'
    base=["zm v","aaeu","zz di","v"]
    baseline=tail(run(base+["zz nono"]))
    letters=string.ascii_lowercase
    for a,b in itertools.product(letters,repeat=2):
        op=a+b
        if op in KNOWN: continue
        seg=tail(run(base+["zz "+op]))
        if "Invalid!" not in seg:
            print("VALID",op,repr(seg[-120:]))
            sys.stdout.flush()
    print("DONE")
