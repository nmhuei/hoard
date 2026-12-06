import argparse
import hashlib
import json
import os
import re
import socket
import subprocess
import sys

MODULUS = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74"
    "020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F1437"
    "4FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
    "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF05"
    "98DA48361C55D39A69163FA8FD24CF5F83655D23DCA3AD961C62F356208552BB"
    "9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B"
    "E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF695581718"
    "3995497CEA956AE515D2261898FA051015728E5A8AAAC42DAD33170D04507A33"
    "A85521ABDF1CBA64ECFB850458DBEF0A8AEA71575D060C7DB3970F85A6E1E4C7"
    "ABF5AE8CDB0933D71E8C94E04A25619DCEE3D2261AD2EE6BF12FFA06D98A0864"
    "D87602733EC86A64521F2B18177B200CBBE117577A615D6C770988C0BAD946E2"
    "08E24FA074E5AB3143DB5BFCE0FD108E4B82D120A93AD2CAFFFFFFFFFFFFFFFF",
    16,
)
ORDER = (MODULUS - 1) // 2
GENERATOR = 2
ELEMENT_BYTES = (MODULUS.bit_length() + 7) // 8
SCALAR_BYTES = (ORDER.bit_length() + 7) // 8
FLAG_PATTERN = re.compile(r"bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}")
DEFAULT_CHALL_DIR = "/home/light/Workspace/CTF/bi0sctf-2026/crypto/frostyy/challenge"


def lagrange(party, signers):
    numerator = 1
    denominator = 1
    for j in signers:
        if j != party:
            numerator = (numerator * j) % ORDER
            denominator = (denominator * (j - party)) % ORDER
    return (numerator * pow(denominator, -1, ORDER)) % ORDER


def hash_to_scalar(domain, *parts):
    data = domain + b"".join(len(x).to_bytes(8, "big") + x for x in parts)
    wide = hashlib.shake_256(data).digest(2 * SCALAR_BYTES)
    return int.from_bytes(wide, "big") % ORDER


class SocketTransport:
    def __init__(self, host, port, timeout=30):
        self.sock = socket.create_connection((host, int(port)), timeout=timeout)
        self.sock.settimeout(30)
        self.buf = b""

    def read_until(self, marker):
        target = marker.encode()
        while target not in self.buf.replace(b"\r\n", b"\n"):
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("Unexpected EOF from remote")
            self.buf += chunk
        normalized = self.buf.replace(b"\r\n", b"\n")
        idx = normalized.index(target) + len(target)
        out = normalized[:idx]
        self.buf = normalized[idx:]
        return out.decode(errors="replace")

    def send_line(self, line):
        self.sock.sendall((line + "\n").encode())

    def read_rest(self):
        chunks = [self.buf]
        self.buf = b""
        self.sock.settimeout(5)
        while True:
            text = b"".join(chunks).decode(errors="replace")
            if FLAG_PATTERN.search(text):
                return text
            try:
                chunk = self.sock.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks).decode(errors="replace")

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


class SubprocessTransport:
    def __init__(self, chall_py):
        self.proc = subprocess.Popen(
            [sys.executable, "-u", chall_py],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=os.path.dirname(os.path.abspath(chall_py)),
        )
        self.buf = b""

    def read_until(self, marker):
        target = marker.encode()
        while target not in self.buf.replace(b"\r\n", b"\n"):
            ch = self.proc.stdout.read(1)
            if not ch:
                raise RuntimeError("Unexpected EOF from challenge subprocess")
            self.buf += ch
        normalized = self.buf.replace(b"\r\n", b"\n")
        idx = normalized.index(target) + len(target)
        out = normalized[:idx]
        self.buf = normalized[idx:]
        return out.decode(errors="replace")

    def send_line(self, line):
        self.proc.stdin.write((line + "\n").encode())
        self.proc.stdin.flush()

    def read_rest(self):
        rest = self.buf + self.proc.stdout.read()
        self.buf = b""
        self.proc.wait()
        return rest.decode(errors="replace")

    def close(self):
        for stream in (self.proc.stdin, self.proc.stdout, self.proc.stderr):
            try:
                if stream is not None:
                    stream.close()
            except OSError:
                pass
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self.proc.kill()


def parse_host_port(value):
    if not value:
        return None, None
    text = value.strip()
    m = re.search(r"^(?:[a-zA-Z0-9+.-]+://)?\[?([^:/\]]+)\]?:(\d+)(?:/.*)?$", text)
    if m:
        return m.group(1), int(m.group(2))
    parts = text.split()
    if len(parts) >= 2 and parts[-1].isdigit():
        return parts[-2], int(parts[-1])
    return None, None


def find_challenge_py(search_roots):
    seen = set()
    for root in search_roots:
        if not root:
            continue
        root = os.path.abspath(root)
        if os.path.isfile(root) and os.path.basename(root) == "challenge.py":
            return root
        if root in seen or not os.path.isdir(root):
            continue
        seen.add(root)
        candidates = [
            os.path.join(root, "challenge.py"),
            os.path.join(root, "src", "challenge.py"),
            os.path.join(root, "frostyy", "src", "challenge.py"),
            os.path.join(root, "challenge", "frostyy", "src", "challenge.py"),
        ]
        for path in candidates:
            if os.path.isfile(path):
                return path
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [
                d for d in dirnames if d not in ("scratch", "stages", ".git", "__pycache__")
            ]
            if "challenge.py" in filenames:
                return os.path.join(dirpath, "challenge.py")
    raise FileNotFoundError("challenge.py not found")


def resolve_endpoint():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--host", "-H", "--rhost", dest="host")
    parser.add_argument("--port", "-p", "--rport", dest="port", type=int)
    parser.add_argument("--url", "-u", "--target-url", dest="url")
    parser.add_argument("--target", "-t", dest="target")
    parser.add_argument(
        "--addr",
        "--address",
        "--endpoint",
        "--remote",
        "--connection-info",
        "--connect",
        dest="addr",
    )
    parser.add_argument("--challenge-dir", "--challenge_dir", dest="challenge_dir")
    args, extra = parser.parse_known_args()

    host = args.host
    port = args.port
    chall_dir_arg = args.challenge_dir
    if host and not port:
        h, p = parse_host_port(host)
        if h and p:
            host, port = h, p
    for candidate in (args.url, args.target, args.addr):
        if not (host and port) and candidate:
            h, p = parse_host_port(candidate)
            if h and p:
                host, port = h, p

    positionals = [tok for tok in extra if not tok.startswith("-")]
    if not (host and port) and positionals:
        for tok in positionals:
            h, p = parse_host_port(tok)
            if h and p:
                host, port = h, p
                break
        if not (host and port):
            if len(positionals) == 1 and os.path.exists(positionals[0]):
                chall_dir_arg = chall_dir_arg or positionals[0]
            elif len(positionals) >= 2 and positionals[-1].isdigit():
                host, port = positionals[-2], int(positionals[-1])
            else:
                h, p = parse_host_port(" ".join(positionals))
                if h and p:
                    host, port = h, p

    def check_env_group(host_keys, port_keys, url_keys, allow_single_last_host=True):
        nonlocal host, port
        if not host and not port:
            for hk, pk in zip(host_keys, port_keys):
                hv = os.environ.get(hk)
                pv = os.environ.get(pk)
                if hv and pv and pv.strip().isdigit():
                    host, port = hv.strip(), int(pv.strip())
                    return
            for uk in url_keys:
                uv = os.environ.get(uk)
                if uv:
                    h, p = parse_host_port(uv)
                    if h and p:
                        host, port = h, p
                        return
        if not host:
            scan_hosts = host_keys if allow_single_last_host else host_keys[:-1]
            for hk in scan_hosts:
                hv = os.environ.get(hk)
                if hv and hv.strip():
                    h, p = parse_host_port(hv)
                    if h and p:
                        host, port = h, p
                    else:
                        host = hv.strip()
                    break
        if not port:
            for pk in port_keys:
                pv = os.environ.get(pk)
                if pv and pv.strip().isdigit():
                    port = int(pv.strip())
                    break

    if not (host and port):
        check_env_group(
            ("CTF_HOST", "CTF_TARGET_HOST"),
            ("CTF_PORT", "CTF_TARGET_PORT"),
            (
                "CTF_TARGET_URL",
                "CTF_URL",
                "CTF_TARGET",
                "CTF_CONNECTION_INFO",
                "CTF_CONNECTION",
                "CTF_ENDPOINT",
                "CTF_ADDR",
                "CTF_REMOTE",
            ),
            allow_single_last_host=True,
        )

    if not (host and port):
        check_env_group(
            (
                "TARGET_HOST",
                "REMOTE_HOST",
                "CHALLENGE_HOST",
                "CHALL_HOST",
                "SERVICE_HOST",
                "INSTANCE_HOST",
                "CANARY_HOST",
                "RHOST",
                "HOST",
            ),
            (
                "TARGET_PORT",
                "REMOTE_PORT",
                "CHALLENGE_PORT",
                "CHALL_PORT",
                "SERVICE_PORT",
                "INSTANCE_PORT",
                "CANARY_PORT",
                "RPORT",
                "PORT",
            ),
            (
                "CONNECTION_INFO",
                "TARGET_URL",
                "TARGET_ADDR",
                "TARGET",
                "REMOTE_URL",
                "REMOTE_ADDR",
                "REMOTE",
                "CHALLENGE_URL",
                "CHALL_URL",
                "ENDPOINT",
                "SERVICE_URL",
                "SERVICE_ADDR",
                "CANARY_URL",
                "CANARY_ADDR",
                "ADDR",
                "URL",
            ),
            allow_single_last_host=False,
        )

    if host and not port:
        port = 6000
    if port and not host:
        host = "127.0.0.1"

    return host, port, chall_dir_arg


def open_transport():
    host, port, chall_dir_arg = resolve_endpoint()
    if host and port:
        return SocketTransport(host, port)

    if chall_dir_arg:
        return SubprocessTransport(find_challenge_py([chall_dir_arg]))

    try:
        return SocketTransport("127.0.0.1", 6000, timeout=1)
    except OSError:
        pass

    roots = [
        os.environ.get("CTF_CHALLENGE_DIR"),
        os.environ.get("CHALLENGE_DIR"),
        os.getcwd(),
        os.path.dirname(os.path.abspath(__file__)),
        DEFAULT_CHALL_DIR,
    ]
    return SubprocessTransport(find_challenge_py(roots))


def solve():
    io = open_transport()
    try:
        banner = io.read_until("4. Quit\n> ")
        pk = int(re.search(r"Public key:\s*(0x[0-9a-fA-F]+)", banner).group(1), 16)
        message = bytes.fromhex(re.search(r"Message:\s*([0-9a-fA-F]+)", banner).group(1))
        honest = json.loads(re.search(r"Honest parties:\s*(\[[^\]]+\])", banner).group(1))
        corrupt = json.loads(re.search(r"Compromised parties:\s*(\[[^\]]+\])", banner).group(1))
        shares = {}
        for m in re.finditer(r"x_(\d+)\s*=\s*(0x[0-9a-fA-F]+)", banner):
            shares[int(m.group(1))] = int(m.group(2), 16)
        signers_raw = re.search(r"Signing request set:\s*\(([^)]+)\)", banner).group(1)
        signers = tuple(int(x) for x in re.findall(r"\d+", signers_raw))

        h0, h1 = honest
        c0, c1 = corrupt

        def query_ppo(party):
            io.send_line("1")
            io.read_until("Honest party ID: ")
            io.send_line(str(party))
            out = io.read_until("4. Quit\n> ")
            m = re.search(
                r"Token:\s*\[\s*['\"]?(0x[0-9a-fA-F]+)['\"]?\s*,\s*['\"]?(0x[0-9a-fA-F]+)['\"]?\s*\]",
                out,
            )
            return int(m.group(1), 16), int(m.group(2), 16)

        tok_h0 = query_ppo(h0)
        tok_h1 = query_ppo(h1)

        lam_h0 = lagrange(h0, signers)
        alt_set = tuple(sorted((h0, c0, c1)))
        mu_h0 = lagrange(h0, alt_set)
        mu_c0 = lagrange(c0, alt_set)
        mu_c1 = lagrange(c1, alt_set)
        alpha = (mu_h0 * pow(lam_h0, -1, ORDER)) % ORDER

        exp = (alpha - 1) % ORDER
        r_c0 = (pow(tok_h0[0], exp, MODULUS) * pow(tok_h1[0], -1, MODULUS)) % MODULUS
        s_c0 = (pow(tok_h0[1], exp, MODULUS) * pow(tok_h1[1], -1, MODULUS)) % MODULUS

        token_map = {
            str(h0): [hex(tok_h0[0]), hex(tok_h0[1])],
            str(h1): [hex(tok_h1[0]), hex(tok_h1[1])],
            str(c0): [hex(r_c0), hex(s_c0)],
        }

        io.send_line("2")
        io.read_until("JSON: ")
        io.send_line(json.dumps(token_map, separators=(",", ":")))
        out = io.read_until("4. Quit\n> ")
        m = re.search(r"Partial signature:\s*R=(0x[0-9a-fA-F]+),\s*z=(0x[0-9a-fA-F]+)", out)
        big_r = int(m.group(1), 16)
        z_h0 = int(m.group(2), 16)

        c = hash_to_scalar(
            b"FROST2-H2-v1",
            pk.to_bytes(ELEMENT_BYTES, "big"),
            message,
            big_r.to_bytes(ELEMENT_BYTES, "big"),
        )
        z = (alpha * z_h0 + c * (mu_c0 * shares[c0] + mu_c1 * shares[c1])) % ORDER

        assert pow(GENERATOR, z, MODULUS) == (big_r * pow(pk, c, MODULUS)) % MODULUS

        io.send_line("3")
        io.read_until("R (hex): ")
        io.send_line(hex(big_r))
        io.read_until("z (hex): ")
        io.send_line(hex(z))
        res = io.read_rest()
        flag_match = FLAG_PATTERN.search(res)
        assert flag_match is not None, f"Flag not found in output: {res!r}"
        flag = flag_match.group(0)
        assert re.fullmatch(r"bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}", flag)
        print(flag)
    finally:
        io.close()


if __name__ == "__main__":
    solve()
