#!/usr/bin/env python3
import socket
import time

def send_and_recv(sock, msg):
    if msg:
        sock.sendall(msg)
    time.sleep(0.3)
    out = b""
    while True:
        try:
            chunk = sock.recv(4096)
            if not chunk:
                break
            out += chunk
            if len(chunk) < 4096:
                break
        except socket.timeout:
            break
    return out

def main():
    s = socket.create_connection(('172.31.102.101', 10132), timeout=2)
    s.settimeout(1.0)
    
    initial = send_and_recv(s, b"")
    print("=== INITIAL ===")
    print(initial.decode('latin-1'))
    
    # Test config command with some payload
    print("=== CONFIG PROBE ===")
    res = send_and_recv(s, b"config\n")
    print("Prompt:", res.decode('latin-1'))
    res = send_and_recv(s, b"16\n")
    print("Prompt after length:", res.decode('latin-1'))
    res = send_and_recv(s, b"ABCDEFGH12345678")
    print("Result of config:", res.decode('latin-1'))
    
    # Test ping command
    print("=== PING PROBE ===")
    res = send_and_recv(s, b"ping\n")
    print("Ping prompt:", res.decode('latin-1'))
    res = send_and_recv(s, b"my_ping_message\n")
    print("Message prompt / reply:", res.decode('latin-1'))
    res = send_and_recv(s, b"123456789012345678901234")
    print("Trailer reply:", res.decode('latin-1'))
    
    s.close()

if __name__ == '__main__':
    main()
