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

def test_ping():
    s = socket.socket()
    s.settimeout(3)
    s.connect(('172.31.102.101', 10132))
    recv_until(s, b'gateway> ')

    s.sendall(b'ping\n')
    recv_until(s, b'ping> diagnostic message (line): ')
    s.sendall(b'hello\n')
    recv_until(s, b'ping> send 24-byte diagnostic trailer:\n')
    s.sendall(b'B' * 24)
    time.sleep(0.5)
    res = s.recv(4096)
    print("Result 1:", repr(res))
    time.sleep(0.5)
    try:
        res2 = s.recv(4096)
        print("Result 2:", repr(res2))
    except Exception as e:
        print("Result 2 exc:", e)
    s.close()

if __name__ == '__main__':
    test_ping()
