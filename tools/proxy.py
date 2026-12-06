import select
import socket
import threading

def handle(client):
    remote = None
    try:
        req = client.recv(4096)
        if not req.startswith(b"CONNECT "):
            client.sendall(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
            return
        parts = req.split()[1].decode().split(":")
        host = parts[0]
        port = int(parts[1]) if len(parts) > 1 else 443
        remote = socket.create_connection((host, port), timeout=10)
        client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        conns = [client, remote]
        while conns:
            r, _, _ = select.select(conns, [], [], 600)
            if not r:
                continue
            for s in r:
                data = s.recv(16384)
                if not data:
                    return
                (remote if s is client else client).sendall(data)
    except Exception:
        pass
    finally:
        client.close()
        if remote:
            remote.close()

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", 8888))
    s.listen(128)
    print("Proxy listening on 0.0.0.0:8888", flush=True)
    while True:
        client, addr = s.accept()
        threading.Thread(target=handle, args=(client,), daemon=True).start()

if __name__ == "__main__":
    main()
