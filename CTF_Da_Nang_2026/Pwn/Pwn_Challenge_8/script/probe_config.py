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

def test():
    s = socket.socket()
    s.settimeout(3)
    s.connect(('172.31.102.101', 10132))
    recv_until(s, b'gateway> ')

    s.sendall(b'config\n')
    out = recv_until(s, b'config> length (1..512): ')
    print("Prompt:", out.decode('latin1'))

    s.sendall(b'32\n')
    time.sleep(0.1)
    prompt2 = s.recv(4096)
    print("Prompt 2:", repr(prompt2))

    s.sendall(b'A'*32)
    time.sleep(0.2)
    res = s.recv(4096)
    print("Res after blob:", repr(res))

    s.close()

if __name__ == '__main__':
    test()
