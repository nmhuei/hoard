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
            if not d: break
            out+=d
    except socket.timeout: pass
    return out
print("MENU:",drain(2)[:80])
s.sendall(b"2\n")
print("DESC chunk:",drain(2)[-80:])
s.sendall(code.encode()+b"\nEOF\n")
time.sleep(3)
r1=drain(5)
print("AFTER EOF len",len(r1))
sys.stdout.write(r1.decode("latin1")[-400:])
# if it seems to be waiting for inputs, the grader likely feeds them itself.
# probe: send a blank line then EOF marker to unblock any pending fi
s.sendall(b"\n")
time.sleep(2)
r2=drain(5)
print("\n--- after sending blank line ---")
sys.stdout.write(r2.decode("latin1"))
s.close()
