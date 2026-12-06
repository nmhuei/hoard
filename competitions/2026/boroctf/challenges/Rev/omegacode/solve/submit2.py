import socket,sys,time
sys.path.insert(0,"/work/solve")
import loop
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
prog,L,P=loop.build2()
code="\n".join(prog)
s=socket.create_connection((HOST,PORT),timeout=15)
s.settimeout(2)
# drain menu
try:
    while True: s.recv(8192)
except: pass
s.sendall(b"2\n")
time.sleep(0.5)
s.settimeout(2)
try:
    while True: s.recv(8192)
except: pass
# send code
s.sendall(code.encode()+b"\nEOF\n")
# read for up to 90s
start=time.time(); data=b""
s.settimeout(3)
while time.time()-start < 90:
    try:
        d=s.recv(8192)
        if not d:
            data+=b"\n[CLOSED]\n"; break
        data+=d
    except socket.timeout:
        continue
sys.stdout.buffer.write(data)
s.close()
