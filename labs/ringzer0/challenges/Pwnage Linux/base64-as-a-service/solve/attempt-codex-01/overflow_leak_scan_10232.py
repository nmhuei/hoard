#!/usr/bin/env python3
import base64
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def recv_prompt(sock):
    data = b""
    sock.settimeout(6)
    while b"Please enter your base 64 string:" not in data:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
    return data


def query(raw, timeout=4.0):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        recv_prompt(sock)
        sock.sendall(base64.b64encode(raw) + b"\n")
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
            time.sleep(0.01)
        return data


def extract_msg(out):
    marker = b"Your message is:\n"
    if marker not in out:
        return b""
    msg = out.split(marker, 1)[1]
    footer = b"\nThank you for using ringzer0 base64 decoder!"
    if footer in msg:
        msg = msg.split(footer, 1)[0]
    return msg


def main():
    for n in [720, 744, 760, 765, 766, 767, 768, 800, 896, 1024, 1200, 1400, 1600]:
        raw = b"B" * n
        try:
            out = query(raw)
        except Exception as exc:
            print(f"n={n} error={type(exc).__name__}: {exc}")
            continue
        msg = extract_msg(out)
        extra = msg[n:]
        print(
            f"n={n} out_len={len(out)} msg_len={len(msg)} b_count={msg.count(b'B')} "
            f"thank={b'Thank you' in out} extra_len={len(extra)} extra_hex={extra[:32].hex()} "
            f"tail={out[-120:].hex()}"
        )


if __name__ == "__main__":
    main()
