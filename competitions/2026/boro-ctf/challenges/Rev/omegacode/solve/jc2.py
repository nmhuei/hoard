import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=1.5):
    for _ in range(6):
        try:
            s=socket.create_connection((HOST,PORT),timeout=10); break
        except Exception:
            import time; time.sleep(1)
    else: return b""
    payload=b"1\n"+("\n".join(lines)).encode()+b"\nEOF\n"+extra_stdin
    s.sendall(payload); s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: break
            data+=d
    except socket.timeout: pass
    s.close(); return data
def after(out):
    i=out.find(b"| ex\n")
    return out[i+5:] if i>=0 else out
def lit(n):
    s=""
    for _ in range(4): s=chr(97+n%26)+s; n//=26
    return s
# Build: vars m1..m9 each = value to print a distinct char A..I (chr 65..). Use digitsum.
# To print 'A'(65): need digitsum=33 -> value with digit sum 33 e.g. [25,8]=33 -> lit(25*26+8)
def val_for_char(c):
    ds=ord(c)-32
    # represent ds as base26 digits (<=100). use up to 4 digits
    digs=[]
    x=ds
    while x>0:
        digs.append(min(25,x)); x-=min(25,x)
    while len(digs)<1: digs=[0]
    n=0
    for d in digs: n=n*26+d
    return n
if __name__=="__main__":
    V=int(sys.argv[1])
    # markers print letters A B C D E at 5 spots; jump V before them; observe which letter appears
    chars="ABCDE"
    prog=["zm j",lit(V)]
    # spots
    for idx,ch in enumerate(chars):
        prog+=["zm "+["a","b","c","d","e"][idx],lit(val_for_char(ch))]
    # the jump first
    prog+=["zz di","j","zz do","X"]
    JLINE=len(prog)  # line right after X
    for idx,ch in enumerate(chars):
        v=["a","b","c","d","e"][idx]
        prog+=["zz di",v,"zz fr"]
    prog+=["ex"]
    out=after(run(prog))
    print("V=%d JLINE_after_X=%d"%(V,JLINE), repr(out[:40]))
