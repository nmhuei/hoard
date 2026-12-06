import socket, sys, string, time

HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174

def run(lines, extra_stdin=b"", wait=2.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    payload=b"1\n"+("\n".join(lines)).encode()+b"\nEOF\n"+extra_stdin
    s.sendall(payload)
    s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(4096)
            if not d: break
            data+=d
    except socket.timeout:
        pass
    s.close()
    return data.decode(errors="replace")

if __name__=="__main__":
    # probe a single opcode validity
    op=sys.argv[1]
    out=run(["zz "+op])
    inv = ("Invalid! 'zz %s'"%op) in out
    print(op, "INVALID" if inv else "ok")
    print(out[out.find("YOUR CODE"):])
