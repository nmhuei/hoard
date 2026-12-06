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
INVARS=["a","b","e","f","g","h","u","w","y"]   # 9 input-storage vars (avoid X,x and consts)
PROMPT="Input your code, line by line. Type EOF to finish:"
HEADER="===YOUR CODE===:"

# We build with symbolic jump-target placeholders, then resolve.
# do X uses digitsum(value)+1 as the line to resume. We push jump VALUES from vars whose
# digitsum encodes the target. To branch (EOF vs data) we use: e=eq(len,3); val=ma(BASEVAL, mm(e,DIFF)).

def emit_char_fr(ch):
    ds=ord(ch)-32
    assert 0<=ds<=100,(ch,ds)
    return ["zm q",lit(vds(ds)),"zz di","q","zz fr"]
def emit_str_fr(s):
    out=[]
    for ch in s: out+=emit_char_fr(ch)
    return out
def emit_str_nl(s):
    # print s + newline (last char via fo to add newline)
    out=emit_str_fr(s[:-1])
    ds=ord(s[-1])-32
    out+=["zm q",lit(vds(ds)),"zz di","q","zz fo"]
    return out

def build(maxn=9, blank=False):
    # PASS layout with dummies, compute line numbers of EMIT_j and read-guard targets.
    def assemble(targets):
        # targets: dict label->jump_value (a vds value). Two labels per read-slot guard (EMIT_j),
        # placeholders ok in pass1.
        head=[]
        for nm,vl in [("z",0),("o",1),("p",PIPE),("k",17),("n",3),("q",0),("m",0)]:
            head+=["zm "+nm,lit(vl)]
        # also DIFF/base vars per guard are inline literals; we precompute per-slot in targets.
        L=[]  # body
        # READ PHASE: for slot j=0..maxn-1, read into INVARS[j]; guard: if len==3 -> jump EMIT_j
        read_guard_pos=[]  # remember positions to patch base/diff literals if needed
        for j in range(maxn):
            # fi -> m
            L+=["zz fi","zz do","m"]
            # compute e=eq(len(m),3)
            L+=["zz di","m","zz sl","zz di","n","zz eq"]
            # val = ma( CONT_NEXT , mm(e, DIFF_j) ) ; CONT_NEXT = value to FALL THROUGH (store & continue)
            # We want: data(e=0) -> continue to store (next line); EOF(e=1) -> jump EMIT_j.
            # do X resumes at digitsum(val)+1. For "continue to next line" we set val so digitsum+1 == nextline.
            # For EOF, digitsum+1 == EMIT_j line.
            # val = CONTVAL + e*(EMITVAL - CONTVAL). Use placeholders 'cj','dj' vars.
            L+=["zz di","D%d"%j,"zz mm","zz di","C%d"%j,"zz ma","zz do","X"]
            # store: m -> INVARS[j]
            L+=["zz do",INVARS[j]]   # note: after do X 'continue', execution resumes at THIS line (the store)
            # Actually do X always jumps; for "continue" we made val point to this store line.
        # After reading maxn inputs, the next line is the EMIT for maxn (read exactly maxn, next must be EOF)
        # Add a final guard: read one more; if EOF jump EMIT_maxn; (no else)
        L+=["zz fi","zz do","m"]
        L+=["zz di","m","zz sl","zz di","n","zz eq"]
        L+=["zz di","Dz","zz mm","zz di","Cz","zz ma","zz do","X"]
        # EMIT blocks for j=0..maxn
        emit_lines={}
        for j in range(0,maxn+1):
            emit_lines[j]=len(head)+len(L)+1  # 1-indexed start line
            blk=[]
            blk+=emit_str_nl(PROMPT)
            blk+=emit_str_nl(HEADER)
            if blank:
                pass  # blank handled elsewhere; skip for now
            for idx in range(j):
                # "i | <invar>"  : digit, space, pipe, space, then var via fo (adds nl)
                dline=[]
                dline+=["zm q",lit(vds(17+idx)),"zz di","q","zz fr"]  # digit (idx+1)
                dline+=["zz di","z","zz fr"]
                dline+=["zz di","p","zz fr"]
                dline+=["zz di","z","zz fr"]
                dline+=["zz di",INVARS[idx],"zz fo"]
                blk+=dline
            blk+=["ex"]
            L+=blk
        return head,L,emit_lines
    # PASS1
    head,L,emit_lines=assemble({})
    prog=head+L
    # Now resolve C/D placeholders. We need actual line numbers.
    # Recompute precisely: find positions. Easier: rebuild head with real const values for C/D vars.
    # C_j (continue/base) value: digitsum = (storeline_j - 1). store line for slot j is right after its do X.
    # We must locate each slot's store line and each EMIT_j line.
    # Rebuild a fresh assemble that injects real literals.
    HLEN=len(head)
    # Map: we know structure; recompute line offsets deterministically.
    # head: 7 consts *2 =14 lines
    # Each read-slot block length:
    SLOT_LEN=3+6+8+2  # fi,do,m(3) + di,m,sl,di,n,eq(6) + di,Dj,mm,di,Cj,ma,do,X(8) + do,INVAR(2)
    # final guard block:
    FG_LEN=3+6+8      # fi,do,m + di m sl di n eq + di Dz mm di Cz ma do X
    base_body=HLEN
    store_line={}
    emit_start={}
    cur=HLEN
    for j in range(maxn):
        # block starts at cur+1 (1-indexed)
        blockstart=cur+1
        # store line = blockstart + (3+6+8) ... the "do INVAR" is the last 2 lines; the do is at:
        store_line[j]= blockstart + (3+6+8)   # 1-indexed line of "zz do"
        cur+=SLOT_LEN
    # final guard
    cur+=FG_LEN
    # emit blocks
    def emit_block_len(j):
        n=0
        # PROMPT nl
        n+= (len(PROMPT)-1)*5 + 5   # each char 5 lines; last char also 5 (fo)
        n+= (len(HEADER)-1)*5 + 5
        for idx in range(j):
            n+= 5  # digit:zm q,lit,di,q,fr =5
            n+= 3  # di z fr
            n+= 3  # di p fr
            n+= 3  # di z fr
            n+= 3  # di invar fo
        n+=1  # ex
        return n
    for j in range(0,maxn+1):
        emit_start[j]=cur+1
        cur+=emit_block_len(j)
    # Now set C/D vars. For slot j: continue target = store_line[j]; EOF target = emit_start[j].
    # do X resumes at digitsum(val)+1 => need digitsum(val) == target-1.
    # CVAL_j: digitsum = store_line[j]-1 (the CONTINUE/base).
    # EOFVAL_j: digitsum = emit_start[j]-1.
    # val = CVAL + e*(EOFVAL_raw - CVAL_raw). Need raw values with those digitsums.
    cvars={}; dvars={}
    for j in range(maxn):
        cval=vds(store_line[j]-1)
        eofval=vds(emit_start[j]-1)
        if eofval<=cval: eofval=cval+vds(50)  # ensure positive diff; digitsum may shift but we recompute below
        cvars["C%d"%j]=cval
        dvars["D%d"%j]=eofval-cval
    # final guard: continue target = emit_start? Actually after maxn reads, the next read's data branch
    # would be slot maxn but we don't store more; if data (not EOF) we have >maxn inputs -> spec says max 9,
    # so treat: data branch -> jump to EMIT_maxn anyway (best effort). EOF -> EMIT_maxn.
    czval=vds(emit_start[maxn]-1)
    cvars["Cz"]=czval
    dvars["Dz"]=0
    # rebuild head to include C/D vars as real consts, then re-run assemble (line numbers shift because
    # head grows!). To avoid shift, we pre-reserved? We didn't. So account for added header lines.
    extra=[]
    for nm,val in list(cvars.items())+list(dvars.items()):
        extra+=["zm "+nm,lit(val)]
    # adding 'extra' to head shifts all body lines by len(extra). Recompute with shift.
    shift=len(extra)
    # redo line computation with HLEN2 = HLEN+shift
    HLEN2=HLEN+shift
    store_line={}; emit_start={}; cur=HLEN2
    for j in range(maxn):
        blockstart=cur+1
        store_line[j]=blockstart+(3+6+8)
        cur+=SLOT_LEN
    cur+=FG_LEN
    for j in range(0,maxn+1):
        emit_start[j]=cur+1
        cur+=emit_block_len(j)
    cvars={}; dvars={}
    for j in range(maxn):
        cval=vds(store_line[j]-1); eofval=vds(emit_start[j]-1)
        if eofval<=cval: eofval=cval+vds(50)
        cvars["C%d"%j]=cval; dvars["D%d"%j]=eofval-cval
    cvars["Cz"]=vds(emit_start[maxn]-1); dvars["Dz"]=0
    extra=[]
    for nm,val in list(cvars.items())+list(dvars.items()):
        extra+=["zm "+nm,lit(val)]
    head2=head+extra
    # rebuild body with same structure (placeholders replaced by var names already present)
    _,L2,_=assemble({})
    prog=head2+L2
    return prog, store_line, emit_start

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

if __name__=="__main__":
    prog,sl,es=build(9)
    if len(sys.argv)>1 and sys.argv[1]=="show":
        for i,l in enumerate(prog,1): print(i,l)
        print("store_line",sl); print("emit_start",es)
        sys.exit()
    n=int(sys.argv[1]) if len(sys.argv)>1 else 2
    stdin="".join("data%d\n"%i for i in range(1,n+1)).encode()+b"EOF\n"
    print(repr(run_compile(prog,stdin)))
