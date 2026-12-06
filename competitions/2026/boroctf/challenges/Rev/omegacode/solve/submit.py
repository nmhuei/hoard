import socket,sys,time
sys.path.insert(0,"/work/solve")
import loop
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
prog,L,P=loop.build2()
code="\n".join(prog)

s=socket.create_connection((HOST,PORT),timeout=15)
def recv_all(t=10):
    import time as _t
    start=_t.time()
    s.settimeout(3); data=b""
    while _t.time()-start < t:
        try:
            d=s.recv(8192)
            if not d: break
            data+=d
        except socket.timeout:
            continue
    return data
# read menu
time.sleep(0.5)
s.settimeout(2);
buf=b""
try:
    buf+=s.recv(8192)
except: pass
s.sendall(b"2\n")
time.sleep(1)
try:
    s.settimeout(2); buf+=s.recv(65536)
except: pass
# now send code then EOF
s.sendall(code.encode()+b"\nEOF\n")
# read everything (give time for test rounds)
out=recv_all(30)
sys.stdout.buffer.write(buf)
sys.stdout.buffer.write(b"\n=====AFTER CODE=====\n")
sys.stdout.buffer.write(out)
s.close()
