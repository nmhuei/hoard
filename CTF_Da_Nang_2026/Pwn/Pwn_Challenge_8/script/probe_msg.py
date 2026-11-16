import socket
import time

def recv_until(s, delim):
    buf = b""
    while delim not in buf:
        chunk = s.recv(1)
        if not chunk:
            break
        buf += chunk
    return buf

def test_exact():
    for l in range(20, 60, 4):
        s = socket.socket()
        s.settimeout(1)
        s.connect(('172.31.102.101', 10132))
        recv_until(s, b'gateway> ')
        s.sendall(b'ping\n')
        recv_until(s, b'diagnostic message (line): ')
        s.sendall(b'A' * l + b'\n')
        time.sleep(0.1)
        res = s.recv(1024)
        print(f"Len {l}: {repr(res)}")
        s.close()

if __name__ == '__main__':
    test_exact()
