import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
PIPE=lit(316367)   # digitsum 92 -> '|'
SPACE=lit(0)       # ' '
def digit(d):      # d=1..9 -> value 16+d gives chr(48+d)
    return lit(16+d)

def build_unrolled(n):
    prog=[]
    # define constants
    prog+=["zm s",SPACE,"zm p",PIPE]
    for i in range(1,n+1):
        prog+=["zm d"+("x"*0),digit(i)]  # reuse var name 'd' each time (redefine)
        # actually redefine var d
    # We'll inline: for each line: fr(digit i); fr(s); fr(p); fr(s); fi; fr
    names="abcefghij"  # 9 single-letter var names for digits 1..9 (avoid s,p)
    prog=["zm s",SPACE,"zm p",PIPE]
    for i in range(1,n+1):
        dv=names[i-1]
        prog+=["zm "+dv,digit(i)]
    for i in range(1,n+1):
        dv=names[i-1]
        prog+=["zz di",dv,"zz fr","zz di","s","zz fr","zz di","p","zz fr","zz di","s","zz fr","zz fi","zz fr"]
    prog+=["ex"]
    return prog

def submit_gauntlet(prog, inputs, wait=3.0):
    for _ in range(5):
        try:
            s=socket.create_connection((HOST,PORT),timeout=10); break
        except Exception:
            import time; time.sleep(1)
    else: return b""
    payload=b"2\n"+("\n".join(prog)).encode()+b"\nEOF\n"
    s.sendall(payload); s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: break
            data+=d
    except socket.timeout: pass
    s.close(); return data

if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 9
    prog=build_unrolled(n)
    out=submit_gauntlet(prog,None)
    print(out.decode("latin1"))
