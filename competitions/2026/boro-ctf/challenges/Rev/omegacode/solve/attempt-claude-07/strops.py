import socket, time
HOST="f7k2mXqL9pRwN4sB.boroctf.com"; PORT=39174
def recv_until(s, deadline, stop=None):
    d=b""; s.settimeout(2.0)
    while time.time()<deadline:
        try: x=s.recv(8192)
        except socket.timeout:
            if stop and stop(d): break
            continue
        if not x: break
        d+=x
        if stop and stop(d): break
    return d
def compile_run(prog_lines, stdin=b"", wait=8.0):
    s=socket.create_connection((HOST,PORT),timeout=10)
    recv_until(s,time.time()+4,stop=lambda d:b"[2]" in d or b"gauntlet" in d.lower())
    s.sendall(b"1\n"+("\n".join(prog_lines)).encode()+b"\nEOF\n"+stdin)
    out=recv_until(s,time.time()+wait)
    s.close(); return out

def tail(out):
    out=out.decode("latin1")
    # everything after the echoed 'ex' line (last source line)
    i=out.rfind("| ex")
    return out[i+4:] if i>=0 else out

# Build string literal: space-separated groups, each char = chr(32 + groupsum)
def strlit(s):
    parts=[]
    for ch in s:
        v=ord(ch)-32
        assert v>=0, ch
        q,r=divmod(v,25)
        parts.append('z'*q + (chr(ord('a')+r) if r else '') if v else 'a')
    return ' '.join(parts)

# Two strings a="foo ", b=" " (or "bar"); apply op; print result raw (fr) then with marker.
def test(op, sa, sb, printmode="fr"):
    prog=["zm a", strlit(sa), "zm b", strlit(sb),
          "zz di","a","zz di","b","zz "+op]
    if printmode=="fr":
        prog += ["zz fr","ex"]
    else:  # force int print
        prog += ["zz fo","ex"]
    out=compile_run(prog)
    return tail(out)

cases = [
    ("ma","foo","bar","fr"),
    ("ma","foo","bar","fo"),
    ("ms","hello ","  ","fr"),     # subtract space -> strip trailing?
    ("ms","  hello","  ","fr"),    # strip leading?
    ("ms","hello","lo","fr"),      # remove suffix substring?
    ("mm","ab","cd","fr"),
    ("eq","abc","abc","fo"),
    ("xx","foo","bar","fr"),
    ("xx","foo","bar","fo"),
    ("dx","foo","bar","fr"),
    ("sl","hello","x","fo"),       # length (b ignored, only a on top after di b? actually sl is unary on top=b)
]
for op,sa,sb,pm in cases:
    try:
        r=test(op,sa,sb,pm)
        print(f"{op} a={sa!r:10} b={sb!r:8} [{pm}] -> {r!r}")
    except Exception as e:
        print(f"{op} ERROR {e}")
    time.sleep(0.2)
