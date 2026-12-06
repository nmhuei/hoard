import socket,sys
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def run(lines, extra_stdin=b"", wait=1.2):
    for _ in range(5):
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

# Program: a counter starts, print it via fr, then unconditional jump to value V.
# We want to find V that re-enters at the print so we see repeated prints (infinite -> truncated).
# Layout source lines:
# 1 zm c        (counter)
# 2 aaar        (=1)  -> fr prints '1'
# 3 zm v        (jump target)
# 4 <lit V>
# 5 zz di
# 6 c
# 7 zz fr       <-- want jump to re-enter here (line 5) to reprint
# 8 zz di
# 9 v
# 10 zz do
# 11 X          (jump to V)
# 12 ex
if __name__=="__main__":
    V=int(sys.argv[1])
    prog=["zm c","aaar","zm v",lit(V),"zz di","c","zz fr","zz di","v","zz do","X","ex"]
    out=after(run(prog))
    print("V=%d"%V, repr(out[:60]))
