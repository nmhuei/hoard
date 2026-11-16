import socket
import struct
import time

def recv_until(s, delim):
    buf = b""
    while delim not in buf:
        chunk = s.recv(1)
        if not chunk:
            break
        buf += chunk
    return buf

def test_offset():
    # Let's see what happens if we send 24 bytes
    # If the function does:
    # read(0, buf, 24);
    # Where is buf?
    # Is buf at rbp-0x10? rbp-0x18? rbp-0x8? or rbp?
    pass
