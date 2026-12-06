import socket,sys,time
sys.path.insert(0,"/work/solve")
import loop
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
prog,L,P=loop.build2()
code="\n".join(prog)
s=socket.create_connection((HOST,PORT),timeout=15)
def drain(t=2):
    s.settimeout(t); out=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: out+=b"[CLOSED]"; break
            out+=d
    except socket.timeout: pass
    return out
drain(2)
s.sendall(b"2\n")
drain(2)
s.sendall(code.encode()+b"\nEOF\n")
time.sleep(2)
print("[after code]", repr(drain(4)[-100:]))
# Now provide test inputs as the 'user', then EOF
s.sendall(b"alpha\nbeta\ngamma\nEOF\n")
time.sleep(2)
print("[after inputs]")
sys.stdout.write(drain(8).decode("latin1"))
s.close()
