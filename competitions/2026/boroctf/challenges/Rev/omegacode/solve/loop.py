import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
PIPE=lit(316367)   # digitsum 92 -> '|'
def vds(ds):
    digs=[]; x=ds
    for _ in range(4):
        d=min(25,x); digs.append(d); x-=d
    n=0
    for d in digs: n=n*26+d
    return n

def build():
    # Vars:
    #  z = 0      (aaaa)
    #  o = 1      (aaab)
    #  s = 0  (space, digitsum 0 -> ' ')  reuse z actually; but fr(z=0)=' '. use z for space.
    #  p = pipe
    #  c = 17 (counter, prints '1')
    #  v = current line string
    #  j helper not needed
    # Header (these are lines; count them):
    P=[]
    P+=["zm z","aaaa"]   # 1-2
    P+=["zm o","aaab"]   # 3-4
    P+=["zm p",PIPE]     # 5-6
    P+=["zm c","aaar"]   # 7-8  (c=17 -> '1')
    P+=["zm v","aaaa"]   # 9-10 (placeholder)
    # LOOP_TOP:
    LOOP=len(P)+1        # 1-indexed line number of next appended line
    P+=["zz fi"]         # read S
    P+=["zz do","v"]     # v=S (pop)
    P+=["zz di","v"]     # push S
    P+=["zz di","z"]     # push 0
    P+=["zz eq"]         # 0 if nonempty, empty if empty
    # need (PRINT-1) added; PRINT line computed after we know layout. Placeholder, fix later.
    # We'll add: di PTGT ; ma ; do X
    idx_ptgt = len(P)    # position where we'll set the literal
    P+=["zz di","PTGTVAR"]  # push (PRINT-1) -- but it's a literal var; define var t=PRINT-1
    P+=["zz ma"]
    P+=["zz do","X"]     # jump to PRINT if nonempty else halt
    PRINT=len(P)+1
    # print block
    P+=["zz di","c","zz fr"]   # digit
    P+=["zz di","z","zz fr"]   # space (z=0 -> ' ')
    P+=["zz di","p","zz fr"]   # pipe
    P+=["zz di","z","zz fr"]   # space
    P+=["zz di","v","zz fo"]   # S + newline
    P+=["zz di","c","zz di","o","zz ma","zz do","c"]  # c=c+1
    P+=["zz di","BTGTVAR","zz do","X"]   # jump back to LOOP
    P+=["ex"]
    # Now we know PRINT and LOOP lines. We needed PTGT=PRINT-1 and BTGT=LOOP-1 as VAR values.
    # But vars must be defined in header BEFORE use. Add definitions for t (PRINT-1) and b (LOOP-1).
    # Re-build with these vars defined in header.
    return None

# The above is messy; do a 2-pass: build with symbolic vars, compute line numbers, then prepend var defs.
def build2():
    PTGT="t"; BTGT="b"
    body=[]
    # header placeholders for z,o,p,c,v,t,b  (7 vars = 14 lines)
    header_vars=[("z",0),("o",1),("p",316367),("c",17),("v",0),(PTGT,0),(BTGT,0)]
    HLEN=len(header_vars)*2
    # body starts at line HLEN+1
    b=[]
    LOOP=HLEN+1
    b+=["zz fi"]
    b+=["zz do","v"]
    b+=["zz di","v"]
    b+=["zz di","z"]
    b+=["zz mm"]          # S*0 -> 0 if nonempty (content-independent), empty if empty
    b+=["zz di",PTGT]
    b+=["zz ma"]          # 0+t=t (digitsum preserved) -> jump; empty+t=empty -> halt
    b+=["zz do","X"]
    PRINT=HLEN+len(b)+1
    b+=["zz di","c","zz fr"]
    b+=["zz di","z","zz fr"]
    b+=["zz di","p","zz fr"]
    b+=["zz di","z","zz fr"]
    b+=["zz di","v","zz fo"]
    b+=["zz di","c","zz di","o","zz ma","zz do","c"]
    b+=["zz di",BTGT,"zz do","X"]
    b+=["ex"]
    # set t=PRINT-1, bb=LOOP-1
    header_vars=[("z",0),("o",1),("p",316367),("c",17),("v",0),(PTGT,vds(PRINT-1)),(BTGT,vds(LOOP-1))]
    head=[]
    for name,val in header_vars:
        head+=["zm "+name,lit(val)]
    return head+b, LOOP, PRINT

def run_compile(prog, stdin, wait=2.0):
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
    prog,LOOP,PRINT=build2()
    if len(sys.argv)>1 and sys.argv[1]=="show":
        for i,l in enumerate(prog,1): print(i,l)
        print("LOOP",LOOP,"PRINT",PRINT)
        sys.exit()
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    stdin="".join("line%d\n"%i for i in range(1,n+1)).encode()
    out=run_compile(prog, stdin)
    i=out.find(b"| ex\n")
    print(repr(out[i+5:]))
