import socket,sys,time
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
def vds(ds):
    # value whose base26 digitsum == ds (ds<=100)
    digs=[]; x=ds
    for _ in range(4):
        d=min(25,x); digs.append(d); x-=d
    n=0
    for d in digs: n=n*26+d
    return n
PIPE=vds(92)  # '|' via fr digitsum 92

def build():
    # 2-pass: build body with symbolic header, compute LOOP/PRINT/HALT line numbers.
    # Header vars (single letters): z=0,o=1,p=PIPE,c=17(counter),v=scratch,
    #   h=3 (compare len to 3), L=loopval, D=diff(halt-loop)
    # We'll compute L and D after layout.
    def assemble(LOOPVAL, DIFFVAL):
        head=[]
        for name,val in [("z",0),("o",1),("p",PIPE),("c",17),("v",0),("h",3),("l",LOOPVAL),("d",DIFFVAL)]:
            head+=["zm "+name, lit(val)]
        body=[]
        # LOOP:
        body+=["zz fi"]            # read S
        body+=["zz do","v"]        # v=S
        body+=["zz di","v"]        # push S
        body+=["zz sl"]            # len(S)
        body+=["zz di","h"]        # push 3
        body+=["zz eq"]            # e = (len==3) -> 1 if EOF, 0 if data
        body+=["zz di","d"]        # push DIFF
        body+=["zz mm"]            # e*DIFF
        body+=["zz di","l"]        # push LOOPVAL
        body+=["zz ma"]            # LOOPVAL + e*DIFF  (=LOOPVAL data / HALTVAL EOF)
        body+=["zz do","X"]        # jump: data->LOOP, EOF->past end (halt)
        # PRINT block (reached only via jump-to-LOOP wrapping? No: data jumps to LOOP which is fi...)
        # PROBLEM: data must go to PRINT then back to LOOP. Restructure below.
        body+=["ex"]
        return head,body
    # The above structure jumps data back to LOOP without printing. Need: data -> PRINT, then PRINT loops to LOOP.
    # Redo: guard jumps to PRINT (next line) when data, to HALT when EOF. PRINT ends by jumping to LOOP.
    def assemble2(PRINTVAL, DIFFVAL, LOOPVAL):
        head=[]
        for name,val in [("z",0),("o",1),("p",PIPE),("c",17),("v",0),("h",3),("r",PRINTVAL),("d",DIFFVAL),("l",LOOPVAL)]:
            head+=["zm "+name, lit(val)]
        HLEN=len(head)
        body=[]
        LOOP=HLEN+1
        body+=["zz fi"]
        body+=["zz do","v"]
        body+=["zz di","v"]
        body+=["zz sl"]
        body+=["zz di","h"]
        body+=["zz eq"]            # e
        body+=["zz di","d"]
        body+=["zz mm"]            # e*DIFF
        body+=["zz di","r"]        # PRINTVAL
        body+=["zz ma"]            # PRINTVAL + e*DIFF -> PRINTVAL(data)/HALTVAL(EOF)
        body+=["zz do","X"]        # data->PRINT, EOF->halt
        PRINT=HLEN+len(body)+1
        body+=["zz di","c","zz fr"]
        body+=["zz di","z","zz fr"]
        body+=["zz di","p","zz fr"]
        body+=["zz di","z","zz fr"]
        body+=["zz di","v","zz fo"]
        body+=["zz di","c","zz di","o","zz ma","zz do","c"]
        body+=["zz di","l","zz do","X"]   # jump back to LOOP
        body+=["ex"]
        return head+body, LOOP, PRINT
    # pass1 dummy
    prog,LOOP,PRINT=assemble2(0,0,0)
    total=len(prog)
    HALT=total+5   # a line past end -> halt
    PRINTVAL=vds(PRINT-1)
    LOOPVAL=vds(LOOP-1)
    HALTVAL=vds(HALT-1) if HALT-1<=100 else vds(100)
    # ensure HALTVAL>PRINTVAL so DIFF positive
    if HALTVAL<=PRINTVAL:
        HALTVAL=PRINTVAL+ (26**3)*5  # bump; digitsum may change but just needs >maxline
    DIFF=HALTVAL-PRINTVAL
    prog,LOOP,PRINT=assemble2(PRINTVAL,DIFF,LOOPVAL)
    return prog,LOOP,PRINT

def run_compile(prog, stdin, wait=3.0, delay_shutdown=None):
    s=socket.create_connection((HOST,PORT),timeout=10)
    s.sendall(b"1\n"+("\n".join(prog)).encode()+b"\nEOF\n")
    time.sleep(0.3)
    s.sendall(stdin)
    if delay_shutdown is not None:
        time.sleep(delay_shutdown); s.shutdown(socket.SHUT_WR)
    s.settimeout(wait); d=b""
    try:
        while True:
            x=s.recv(8192)
            if not x: break
            d+=x
    except: pass
    s.close(); i=d.find(b"| ex\n"); return d[i+5:] if i>=0 else d

if __name__=="__main__":
    prog,LOOP,PRINT=build()
    if len(sys.argv)>1 and sys.argv[1]=="show":
        for i,l in enumerate(prog,1): print(i,l)
        print("LOOP",LOOP,"PRINT",PRINT,"total",len(prog))
        sys.exit()
    # test: feed N data lines + 'EOF' sentinel, NO stdin close (rely on recv timeout)
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    stdin="".join("data%d\n"%i for i in range(1,n+1)).encode()+b"EOF\n"
    print(repr(run_compile(prog, stdin)))
