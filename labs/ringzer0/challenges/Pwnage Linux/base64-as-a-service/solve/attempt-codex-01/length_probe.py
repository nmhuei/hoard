#!/usr/bin/env python3
import base64
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def recv_until_prompt(sock):
    sock.settimeout(5)
    data = b""
    while b"Please enter your base 64 string:" not in data:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
    return data


def run(decoded_len):
    payload = base64.b64encode(b"A" * decoded_len) + b"\n"
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        recv_until_prompt(sock)
        sock.sendall(payload)
        sock.settimeout(2)
        data = b""
        try:
            while True:
                chunk = sock.recv(8192)
                if not chunk:
                    break
                data += chunk
                if b"Thank you for using" in data:
                    time.sleep(0.05)
        except socket.timeout:
            pass
    return data


def main():
    for n in [80, 120, 128, 136, 144, 160, 192, 224, 256, 320, 384, 448, 512,
              640, 768, 896, 1024, 1280, 1536, 2048, 3072, 4096, 8192]:
        try:
            data = run(n)
            tail = data[-80:].replace(b"\n", b"\\n")
            print(f"decoded_len={n:5d} recv_len={len(data):6d} thank={b'Thank you' in data} tail={tail!r}")
        except Exception as exc:
            print(f"decoded_len={n:5d} error={type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
