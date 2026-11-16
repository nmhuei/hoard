import socket

def interact(msg):
    s = socket.socket()
    s.settimeout(5)
    s.connect(('172.31.102.101', 10157))
    banner = s.recv(1024)
    print("Banner:", repr(banner))
    s.sendall(msg + b"\n")
    resp = b""
    while True:
        try:
            chunk = s.recv(1024)
            if not chunk:
                break
            resp += chunk
        except Exception:
            break
    s.close()
    return resp

print("Response to 'hello':")
print(repr(interact(b"hello")))
