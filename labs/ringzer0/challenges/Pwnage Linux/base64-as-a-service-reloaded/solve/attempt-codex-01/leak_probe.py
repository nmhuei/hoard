#!/usr/bin/env python3
import base64
import socket
import struct
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10234


def recv_prompt(sock):
    sock.settimeout(8)
    data = b""
    while b"Please enter your base 64 string:" not in data:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
    return data


def recv_rest(sock, timeout=1.0):
    sock.settimeout(timeout)
    data = b""
    while True:
        try:
            chunk = sock.recv(8192)
        except socket.timeout:
            break
        if not chunk:
            break
        data += chunk
        time.sleep(0.02)
    return data


def query(payload, timeout=1.0):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        recv_prompt(sock)
        sock.sendall(base64.b64encode(payload) + b"\n")
        return recv_rest(sock, timeout=timeout)


def extract_echo(reply):
    marker = b"\nYour message is: \n"
    start = reply.find(marker)
    if start < 0:
        return b""
    start += len(marker)
    end = reply.find(b"\nThank you", start)
    if end < 0:
        return reply[start:]
    return reply[start:end]


def cyclic(n):
    alphabet = b"abcdefghijklmnopqrstuvwxyz"
    out = bytearray()
    for a in alphabet:
        for b in alphabet.upper():
            for c in b"0123456789":
                if len(out) >= n:
                    return bytes(out[:n])
                out += bytes([a, b, c])
    return bytes(out[:n])


def main():
    tests = [
        ("nul-trunc", b"A" * 16 + b"\x00" + b"B" * 16),
        ("512-B", b"B" * 512),
        ("520-C", b"C" * 520),
        ("544-D", b"D" * 544),
        ("600-cyclic", cyclic(600)),
        ("512-plus-qwords", b"E" * 512 + struct.pack("<QQQQ", 0x4141414141414141, 0x4242424242424242, 0x4343434343434343, 0x4444444444444444)),
    ]
    for name, payload in tests:
        try:
            reply = query(payload)
            echo = extract_echo(reply)
            print(f"=== {name} payload_len={len(payload)} reply_len={len(reply)} echo_len={len(echo)} thank={b'Thank you' in reply} ===")
            print(f"reply_hex_tail={reply[-96:].hex()}")
            print(f"echo_tail={echo[-96:]!r}")
        except Exception as exc:
            print(f"=== {name} error={type(exc).__name__}: {exc} ===")


if __name__ == "__main__":
    main()
