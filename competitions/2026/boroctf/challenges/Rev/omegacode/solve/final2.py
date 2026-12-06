import socket,sys,time
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
def vds(ds):
    digs=[]; x=ds
    for _ in range(4):
        d=min(25,x); digs.append(d); x-=d
    n=0
    for d in digs: n=n*26+d
    return n
PIPE=vds(92)
PROMPT="Input your code, line by line. Type EOF to finish:"
HEADER="===YOUR CODE===:"

def emit_str_fr(s):
    out=[]
    for ch in s:
        out+=["zm q",lit(vds(ord(ch)-32)),"zz di","q","zz fr"]
    return out
def emit_str_nl(s):
    out=emit_str_fr(s[:-1])
    out+=["zm q",lit(vds(ord(s[-1])-32)),"zz di","q","zz fo"]
    return out

def build(blank_mode="none"):
    # header emit, then read-print loop (loop2-style with EOF len==3 detection).
    # blank_mode: "none" | "space" (fo of 0 -> ' \n') | "empty" (needs empty string source)
    def assemble(PRINTVAL,DIFFVAL,LOOPVAL):
        head=[]
        for nm,vl in [("z",0),("o",1),("p",PIPE),("c",17),("h",3),
                      ("r",PRINTVAL),("d",DIFFVAL),("l",LOOPVAL),("q",0),("v",0)]:
            head+=["zm "+nm,lit(vl)]
        body=[]
        # HEADER EMIT (these run once at start)
        body+=emit_str_nl(PROMPT)
        body+=emit_str_nl(HEADER)
        if blank_mode=="space":
            body+=["zm q","aaaa","zz di","q","zz fo"]  # prints ' \n'  (space+newline)
        # LOOP
        LOOP=len(head)+len(body)+1
        body+=["zz fi","zz do","v"]
        body+=["zz di","v","zz sl","zz di","h","zz eq"]   # e=(len==3)
        body+=["zz di","d","zz mm","zz di","r","zz ma","zz do","X"]
        PRINT=len(head)+len(body)+1
        body+=["zz di","c","zz fr","zz di","z","zz fr","zz di","p","zz fr","zz di","z","zz fr","zz di","v","zz fo"]
        body+=["zz di","c","zz di","o","zz ma","zz do","c"]
        body+=["zz di","l","zz do","X"]
        body+=["ex"]
        return head+body, LOOP, PRINT
    prog,LOOP,PRINT=assemble(0,0,0)
    total=len(prog); HALT=total+6
    # do X jumps to RAW value+1 -> to reach line L push (L-1).
    PRINTVAL=PRINT-1; LOOPVAL=LOOP-1
    HALTVAL=HALT-1
    DIFF=HALTVAL-PRINTVAL
    prog,LOOP,PRINT=assemble(PRINTVAL,DIFF,LOOPVAL)
    return prog

def run_compile(prog, stdin=b"", wait=3.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    s.sendall(b"1\n"+("\n".join(prog)).encode()+b"\nEOF\n")
    time.sleep(0.3); s.sendall(stdin)
    s.settimeout(wait); d=b""
    try:
        while True:
            x=s.recv(8192)
            if not x: break
            d+=x
    except: pass
    s.close(); i=d.find(b"| ex\n"); return d[i+5:] if i>=0 else d

def submit(prog, wait=70):
    s=socket.create_connection((HOST,PORT),timeout=10); s.settimeout(3)
    try:
        while True:
            if not s.recv(8192): break
    except: pass
    s.sendall(b"2\n"); time.sleep(1)
    try:
        while True:
            if not s.recv(8192): break
    except: pass
    s.sendall(("\n".join(prog)).encode()+b"\nEOF\n")
    start=time.time(); s.settimeout(4); d=b""
    while time.time()-start<wait:
        try:
            x=s.recv(8192)
            if not x: break
            d+=x
            if b"Sorry" in d or b"boro" in d.lower() or b"pass" in d or b"BORO" in d: break
        except socket.timeout: continue
    s.close(); i=d.rfind(b"| ex"); return d[i:]

if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else "test"
    bm=sys.argv[2] if len(sys.argv)>2 else "space"
    prog=build(bm)
    if mode=="test":
        print(repr(run_compile(prog, b"foo\nbar\nEOF\n")))
    elif mode=="submit":
        print(repr(submit(prog)))
