import socket, string, time, sys

HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174

def run(lines, extra_stdin=b"", wait=1.2):
    s=socket.create_connection((HOST,PORT),timeout=10)
    payload=b"1\n"+("\n".join(lines)).encode()+b"\nEOF\n"+extra_stdin
    s.sendall(payload)
    s.settimeout(wait)
    data=b""
    try:
        while True:
            d=s.recv(8192)
            if not d: break
            data+=d
    except socket.timeout:
        pass
    s.close()
    return data

# baseline: define a var with value, push it twice, then OP, then try print
# context gives 2 stack items so binary/unary ops won't underflow
def classify(op):
    prog=["zm a","aaae","zz di","a","zz di","a","zz "+op]
    out=run(prog).decode(errors="replace")
    seg=out[out.find("YOUR CODE"):]
    inv = "Invalid!" in seg
    return inv, seg

letters=string.ascii_lowercase
import itertools
known=[]
for a,b in itertools.product(letters,repeat=2):
    op=a+b
    inv,seg=classify(op)
    # unknown ops are silently ignored -> NOT invalid AND no extra effect
    # we mark "valid candidate" if NOT invalid -> but unknowns also not invalid.
    # Instead: print all that are INVALID with 2 items on stack (means op exists & dislikes 2 items)
    if inv:
        print("INV", op)
        sys.stdout.flush()
print("done")
