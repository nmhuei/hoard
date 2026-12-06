import socket, sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=2.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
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
def show(lines, stdin=b"", wait=2.0):
    out=run(lines, stdin, wait).decode(errors="replace")
    i=out.find("YOUR CODE")
    print(out[i:])
if __name__=="__main__":
    import json
    lines=json.loads(sys.argv[1])
    stdin=sys.argv[2].encode().decode("unicode_escape").encode() if len(sys.argv)>2 else b""
    wait=float(sys.argv[3]) if len(sys.argv)>3 else 2.0
    show(lines, stdin, wait)
