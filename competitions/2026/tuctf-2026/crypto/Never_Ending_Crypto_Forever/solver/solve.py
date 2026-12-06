import os
import re
import socket
import sys
import time

MORSE_ENC = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
}
MORSE_DEC = {v: k for k, v in MORSE_ENC.items()}

L3_ALPHA = "TAILORBCDEFGHJKMNPQSUVWXYZ"
L6_ALPHA = "WORLDABCEFGHIJKMNPQSTUVXYZ"
L5_KEY = "SKYBOAT"
L7_KEY = "FIREMAGE"
L7_MORSE = {
    "A": "-.", "B": ".---", "C": ".-.-", "D": ".--", "E": "-", "F": "--.-",
    "G": "..-", "H": "----", "I": "--", "J": "-...", "K": ".-.", "L": "-.--",
    "M": "..", "N": ".-", "O": "...", "P": "-..-", "Q": "..-.", "R": "-.-",
    "S": "---", "T": ".", "U": "--.", "V": "---.", "W": "-..", "X": ".--.",
    "Y": ".-..", "Z": "..--",
}
L7_MORSE_INV = {v: k for k, v in L7_MORSE.items()}


def enc_morse(s):
    return "  ".join(" ".join(MORSE_ENC[c] for c in w) for w in s.split(" "))


def dec_morse(s):
    return " ".join("".join(MORSE_DEC[c] for c in w.split(" ") if c) for w in s.strip().split("  "))


def l2_seq(seq):
    return seq[0::3] + seq[1::3] + seq[2::3]


def inv_l2_seq(seq):
    n = len(seq)
    c0, c1, c2 = (n + 2) // 3, (n + 1) // 3, n // 3
    p0, p1, p2 = seq[:c0], seq[c0:c0 + c1], seq[c0 + c1:]
    out = [None] * n
    for i, x in enumerate(p0):
        out[3 * i] = x
    for i, x in enumerate(p1):
        out[3 * i + 1] = x
    for i, x in enumerate(p2):
        out[3 * i + 2] = x
    return "".join(out) if isinstance(seq, str) else out


def rot13(s):
    return "".join(chr(65 + (ord(c) - 65 + 13) % 26) for c in s)


def vig_enc(s, key):
    return "".join(chr(65 + (ord(c) - 65 + ord(key[i % len(key)]) - 65) % 26) for i, c in enumerate(s))


def vig_dec(s, key):
    return "".join(chr(65 + (ord(c) - 65 - (ord(key[i % len(key)]) - 65)) % 26) for i, c in enumerate(s))


def sub_enc(s, alpha):
    return "".join(alpha[ord(c) - 65] for c in s)


def sub_dec(s, alpha):
    return "".join(chr(65 + alpha.index(c)) for c in s)


def forward_level(lvl, pt):
    if lvl == 0:
        return enc_morse(pt)
    if lvl == 1:
        return enc_morse(rot13(pt))
    if lvl == 2:
        return enc_morse(l2_seq(pt))
    if lvl == 3:
        return enc_morse(sub_enc(pt, L3_ALPHA))
    if lvl == 4:
        return enc_morse(l2_seq(rot13(pt)))
    if lvl == 5:
        return enc_morse(vig_enc(pt, L5_KEY))
    if lvl == 6:
        return enc_morse(l2_seq(sub_enc(pt, L6_ALPHA)))
    if lvl == 7:
        return " ".join(l2_seq([L7_MORSE[c] for c in vig_enc(pt, L7_KEY)]))
    raise ValueError(lvl)


def decrypt_level(lvl, ct):
    if lvl == 0:
        return dec_morse(ct)
    if lvl == 1:
        return rot13(dec_morse(ct))
    if lvl == 2:
        return inv_l2_seq(dec_morse(ct))
    if lvl == 3:
        return sub_dec(dec_morse(ct), L3_ALPHA)
    if lvl == 4:
        return rot13(inv_l2_seq(dec_morse(ct)))
    if lvl == 5:
        return vig_dec(dec_morse(ct), L5_KEY)
    if lvl == 6:
        return sub_dec(inv_l2_seq(dec_morse(ct)), L6_ALPHA)
    if lvl == 7:
        toks = inv_l2_seq(ct.strip().split(" "))
        return vig_dec("".join(L7_MORSE_INV[t] for t in toks), L7_KEY)
    raise ValueError(lvl)


def resolve_target():
    host = os.environ.get("CTF_HOST", "").strip()
    port = os.environ.get("CTF_PORT", "").strip()
    target_url = os.environ.get("CTF_TARGET_URL", "").strip()
    if target_url:
        m = re.match(r"^(?:tcp|http|https)://([^:/]+):(\d+)", target_url)
        if m:
            host = host or m.group(1)
            port = port or m.group(2)
    return host or "chal.tuctf.com", int(port or "30002")


def recv_until_any(sock, patterns, timeout=15.0):
    sock.settimeout(timeout)
    buf = b""
    compiled = [re.compile(p, re.MULTILINE) for p in patterns]
    while True:
        text = buf.decode("utf-8", errors="replace")
        for idx, rx in enumerate(compiled):
            if rx.search(text):
                return idx, text
        chunk = sock.recv(4096)
        if not chunk:
            return -1, buf.decode("utf-8", errors="replace")
        buf += chunk


def solve():
    host, port = resolve_target()
    last_err = None
    sock = None
    for attempt in range(5):
        try:
            sock = socket.create_connection((host, port), timeout=15.0)
            break
        except OSError as exc:
            last_err = exc
            time.sleep(min(2.0 * (attempt + 1), 8.0))
    if sock is None:
        raise RuntimeError(f"Connection failed: {last_err}")

    try:
        kind, text = recv_until_any(sock, [r"What level\? $"])
        if kind != 0:
            raise RuntimeError(f"Unexpected banner: {text!r}")

        for lvl in range(8):
            sock.sendall(f"{lvl}\n".encode())
            kind, text = recv_until_any(sock, [r"Give me text:\n$"])
            if kind != 0:
                raise RuntimeError(f"Unexpected level prompt on {lvl}: {text!r}")

            probe = "ABCD"
            sock.sendall(f"{probe}\n".encode())
            kind, text = recv_until_any(sock, [r"Decrypt [^\n]+\n$"])
            if kind != 0:
                raise RuntimeError(f"Unexpected encrypt reply on {lvl}: {text!r}")

            enc_match = re.search(r"encrypted is ([^\n]+)", text)
            if not enc_match:
                raise RuntimeError(f"Missing encrypted line on {lvl}: {text!r}")
            enc_ct = enc_match.group(1).strip()
            assert forward_level(lvl, probe) == enc_ct
            assert decrypt_level(lvl, enc_ct) == probe

            pending_text = text
            while True:
                flag_m = re.search(r"TUCTF\{[^}]+\}", pending_text)
                if flag_m:
                    print(flag_m.group(0))
                    return 0

                chal_matches = re.findall(r"Decrypt ([^\n]+)", pending_text)
                if not chal_matches:
                    if "What level? " in pending_text:
                        break
                    raise RuntimeError(f"Unexpected state on {lvl}: {pending_text!r}")

                ct = chal_matches[-1].strip()
                pt = decrypt_level(lvl, ct)
                assert forward_level(lvl, pt) == ct
                sock.sendall(f"{pt}\n".encode())

                kind, pending_text = recv_until_any(
                    sock,
                    [
                        r"TUCTF\{[^}]+\}",
                        r"What level\? $",
                        r"Decrypt [^\n]+\n$",
                    ],
                )
                flag_m = re.search(r"TUCTF\{[^}]+\}", pending_text)
                if flag_m:
                    print(flag_m.group(0))
                    return 0
                if kind == 1:
                    break
                if kind == -1:
                    raise RuntimeError(f"EOF on level {lvl}: {pending_text!r}")
    finally:
        sock.close()
    raise RuntimeError("Completed levels without observing flag")


if __name__ == "__main__":
    sys.exit(solve())
