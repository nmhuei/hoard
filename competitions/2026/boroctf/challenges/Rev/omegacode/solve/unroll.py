import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
PIPE=lit(316367)   # '|'
def val_digitsum(ds):
    # return a 4-digit base26 value whose digit-sum == ds (ds<=100)
    digs=[]
    x=ds
    for _ in range(4):
        d=min(25,x); digs.append(d); x-=d
    # digs has 4 entries summing to ds
    n=0
    for d in digs: n=n*26+d
    return n

def build(n=9):
    # vars: z=0, p=pipe, c1..c9 digits, v scratch, plus a per-iteration jump target var.
    # We need jump-target literals = (PRINTBLOCK_line - 1). Two-pass.
    names=["a","b","e","f","g","h","i","j","k"]  # digit vars 1..9 (avoid z,p,v)
    tnames=["c","d","l","m","n","o","q","r","s"]  # 9 single-letter target vars
    # First pass: build body with placeholder target vars tt1..ttn, compute line numbers.
    # header vars: z,p, digits(n), v, targets(n)
    def assemble(targets):
        head=[]
        head+=["zm z","aaaa"]
        head+=["zm p",PIPE]
        for k in range(n):
            head+=["zm "+names[k],lit(17+k)]   # 17->'1'
        head+=["zm v","aaaa"]
        for k in range(n):
            head+=["zm "+tnames[k],lit(targets[k])]
        body=[]
        for k in range(n):
            # guard
            body+=["zz fi"]
            body+=["zz do","v"]
            body+=["zz di","v"]
            body+=["zz di","z"]
            body+=["zz eq"]
            body+=["zz di",tnames[k]]
            body+=["zz ma"]
            body+=["zz do","X"]
            # PRINT block (jump lands here when nonempty)
            body+=["zz di",names[k],"zz fr"]
            body+=["zz di","z","zz fr"]
            body+=["zz di","p","zz fr"]
            body+=["zz di","z","zz fr"]
            body+=["zz di","v","zz fo"]
        body+=["ex"]
        return head,body
    # compute targets: need PRINTBLOCK line for each k. Do pass with dummy targets to get layout.
    head,body=assemble([0]*n)
    HLEN=len(head)
    # find each PRINT block start. Each iteration block length:
    GUARD=8  # fi,do,v,di,v,di,z,eq,di,tX,ma,do,X -> count lines
    # actually count: ["zz fi","zz do","v","zz di","v","zz di","z","zz eq","zz di","tX","zz ma","zz do","X"] =13 lines
    GUARD=13
    PRINTLEN=14  # di,name,fr, di,z,fr, di,p,fr, di,z,fr, di,v,fo =15? count
    # count print: zz di,name,zz fr (3) *4 =12, + zz di,v,zz fo (3) =15
    PRINTLEN=15
    BLOCK=GUARD+PRINTLEN
    targets=[]
    for k in range(n):
        block_start=HLEN+k*BLOCK+1   # 1-indexed line of "zz fi" for iter k
        print_line=block_start+GUARD # line of first print instr
        targets.append(val_digitsum(print_line-1)) # do X uses digitsum; need digitsum==printline-1
    head,body=assemble(targets)
    return head+body

def run_compile(prog, stdin, wait=2.5):
    for _ in range(6):
        try:
            s=socket.create_connection((HOST,PORT),timeout=10); break
        except Exception:
            import time; time.sleep(1)
    else: return b""
    payload=b"1\n"+("\n".join(prog)).encode()+b"\nEOF\n"+stdin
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
    prog=build(9)
    if len(sys.argv)>1 and sys.argv[1]=="show":
        for i,l in enumerate(prog,1): print(i,l)
        sys.exit()
    if len(sys.argv)>1 and sys.argv[1]=="dump":
        open("/work/solve/unroll_prog.txt","w").write("\n".join(prog)); print("written",len(prog)); sys.exit()
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    stdin="".join("line%d\n"%i for i in range(1,n+1)).encode()
    out=run_compile(prog, stdin)
    idx=out.find(b"| ex\n")
    print(repr(out[idx+5:]))
