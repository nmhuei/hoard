import socket, time

HOST = "f7k2mXqL9pRwN4sB.boroctf.com"
PORT = 39174

def recv_until(s, deadline, stop=None):
    d = b""
    s.settimeout(2.0)
    while time.time() < deadline:
        try:
            x = s.recv(8192)
        except socket.timeout:
            if stop and stop(d): break
            continue
        if not x: break
        d += x
        if stop and stop(d): break
    return d

def raw_gauntlet(prog_bytes, wait=30.0):
    s = socket.create_connection((HOST, PORT), timeout=10)
    recv_until(s, time.time()+4, stop=lambda d: b"[2]" in d or b"gauntlet" in d.lower())
    s.sendall(b"2\n")
    intro = recv_until(s, time.time()+6, stop=lambda d: b"finish" in d.lower())
    s.sendall(prog_bytes)
    out = recv_until(s, time.time()+wait,
                     stop=lambda d: b"boroctf{" in d.lower() or b"sorry" in d.lower())
    s.close()
    return intro, out

# Probe program source with deliberately padded + blank lines.
# Goal: read how the interpreter's code-echo renders them (strip? skip blanks?).
# Use lines that won't fatally crash the reader. We end with EOF.
probe_lines = [
    "zm a",
    "aaaa",
    "   zm b   ",      # leading + trailing spaces around a normal token line
    "aaab",
    "",                # blank line
    "  hello world  ", # padded, contains space (would be a string literal area but it's a stray line)
    "ex",
]
payload = ("\n".join(probe_lines)).encode() + b"\nEOF\n"
intro, out = raw_gauntlet(payload)
print("=== INTRO ===")
print(intro.decode(errors="replace"))
print("=== OUT (echo + verdict) ===")
print(repr(out.decode(errors="replace")))
print("=== OUT pretty ===")
print(out.decode(errors="replace"))
