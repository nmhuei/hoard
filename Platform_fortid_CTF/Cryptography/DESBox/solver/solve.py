#!/usr/bin/env python3
import socket
import ssl
import re
import sys

HOST = "desbox-d61e2ffc8ccb.inst4.ctf.fortid.com"
PORT = 1337

if len(sys.argv) > 1 and ":" in sys.argv[1]:
    HOST, PORT = sys.argv[1].split(":")
    PORT = int(PORT)

def recv_until(s, marker):
    buf = b""
    while marker not in buf:
        chunk = s.recv(4096)
        if not chunk:
            break
        buf += chunk
    return buf

def main():
    print(f"[*] Resolving IPv4 for {HOST}...")
    # Force IPv4
    addrinfo = socket.getaddrinfo(HOST, PORT, socket.AF_INET, socket.SOCK_STREAM)
    ip, port = addrinfo[0][4][:2]
    print(f"[*] Connecting to {ip}:{port} over TLS...")

    raw_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    raw_sock.settimeout(15)
    raw_sock.connect((ip, port))

    ctx = ssl.create_default_context()
    s = ctx.wrap_socket(raw_sock, server_hostname=HOST)

    print(f"[*] Connected and TLS established. Waiting for banner...")

    # 1. Wait for prompt
    data = recv_until(s, b"C:\\> ")
    print(f"[*] Received prompt:\n{data.decode('utf-8', errors='replace')}")

    # 2. First KEYB invocation:
    # Key A1 = 0x00 * 24
    # Key B1 = 0x02 * 24
    print("[*] Sending 'KEYB' (Round 1)...")
    s.sendall(b"KEYB\n")
    recv_until(s, b"KEY A> ")
    key_a1 = "00" * 24
    s.sendall(key_a1.encode() + b"\n")
    
    recv_until(s, b"KEY B> ")
    key_b1 = "02" * 24
    s.sendall(key_b1.encode() + b"\n")

    # Read encrypted flag
    resp = recv_until(s, b"Debug ciphertext> ")
    print(f"[*] Round 1 response:\n{resp.decode('utf-8', errors='replace')}")
    match = re.search(r"C:\\FLAG\.BIN encrypted under Key A:\r?\n([0-9a-fA-F]+)", resp.decode("utf-8", errors="replace"))
    if not match:
        print("[-] Failed to find encrypted flag in response:", resp)
        sys.exit(1)
    
    flag_ct = match.group(1).strip()
    print(f"[+] Captured FLAG ciphertext: {flag_ct}")

    # Send dummy ciphertext for Round 1 debug
    s.sendall(b"0000000000000000\n")
    recv_until(s, b"C:\\> ")

    # 3. Second KEYB invocation:
    # Key A2 = 0x04 * 24
    # Key B2 = 0x00 * 24 (identical to Key A1!)
    print("[*] Sending 'KEYB' (Round 2)...")
    s.sendall(b"KEYB\n")
    recv_until(s, b"KEY A> ")
    key_a2 = "04" * 24
    s.sendall(key_a2.encode() + b"\n")

    recv_until(s, b"KEY B> ")
    key_b2 = "00" * 24
    s.sendall(key_b2.encode() + b"\n")

    recv_until(s, b"Debug ciphertext> ")
    print(f"[*] Sending flag ciphertext to Debug ciphertext: {flag_ct}...")
    s.sendall(flag_ct.encode() + b"\n")

    resp2 = recv_until(s, b"C:\\> ")
    print(f"[*] Round 2 response:\n{resp2.decode('utf-8', errors='replace')}")
    debug_match = re.search(r"Debug output:\r?\n([0-9a-fA-F]+)", resp2.decode("utf-8", errors="replace"))
    if not debug_match:
        print("[-] Failed to get debug output:", resp2)
        sys.exit(1)

    decrypted_hex = debug_match.group(1).strip()
    print(f"[+] Decrypted hex: {decrypted_hex}")

    flag_bytes = bytes.fromhex(decrypted_hex)
    print(f"[+] Decrypted bytes: {flag_bytes}")

    flag = flag_bytes.decode("utf-8", errors="replace").rstrip("\x00")
    print(f"\n==========================================")
    print(f"[+] FLAG FOUND: {flag}")
    print(f"==========================================\n")
    
    with open("flag.txt", "w") as f:
        f.write(flag + "\n")
    print("[*] Saved flag to flag.txt")

if __name__ == "__main__":
    main()
