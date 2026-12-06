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

# Emit an arbitrary ASCII char c via fr: need a value whose base26 digitsum == ord(c)-32.
# ord(c)-32 ranges 0..(126-32=94) for printable; max digitsum 100 OK.
# We push the value from a var. To avoid defining tons of vars, we reuse var 'q':
#   zm q <lit>; di q; fr   (3-ish lines)  -- but zm redefines q each time. OK.
# For a NEWLINE after content, emit the last char via fo (adds \n) instead of fr.

class Prog:
    def __init__(self):
        self.lines=[]
    def emit_str_nonl(self, s):
        # emit string s with no trailing newline (all via fr)
        for ch in s:
            ds=ord(ch)-32
            assert 0<=ds<=100, (ch,ds)
            self.lines+=["zm q", lit(vds(ds)), "zz di","q","zz fr"]
    def emit_str_nl(self, s):
        # emit s then a newline. print all but last via fr, last via fo (fo adds \n).
        if s=="":
            # just a newline: fo of a value that prints empty? use fo of 0 prints ' '+\n (bad).
            # Instead emit nothing+newline: print a value via fo whose char is '' impossible;
            # use: emit nothing, then we still need \n. fo of empty string -> '\n'.
            # We get empty string via mm? Hard. So avoid emit_str_nl("").
            raise ValueError("empty")
        self.emit_str_nonl(s[:-1])
        ds=ord(s[-1])-32
        self.lines+=["zm q", lit(vds(ds)), "zz di","q","zz fo"]

def run_compile(prog, stdin=b"", wait=3.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    s.sendall(b"1\n"+("\n".join(prog)).encode()+b"\nEOF\n"+stdin)
    s.settimeout(wait); d=b""
    try:
        while True:
            x=s.recv(8192)
            if not x: break
            d+=x
    except: pass
    s.close(); i=d.find(b"| ex\n"); return d[i+5:] if i>=0 else d

if __name__=="__main__":
    p=Prog()
    p.emit_str_nl("Input your code, line by line. Type EOF to finish:")
    p.lines.append("ex")
    print(repr(run_compile(p.lines)))
