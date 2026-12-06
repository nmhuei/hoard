import json
import os
import re
import shutil
import socket
import subprocess
import sys
from hashlib import sha256, shake_256
from urllib.parse import urlparse
from pycryptosat import Solver

W = 64
L_TAPS = (0, 1, 3, 4)
F_TAPS = (0, 13, 27, 42, 58)
F_TT = 0xF8898537
FLAG_RE = re.compile(r"^bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}$")


def f_bool(taps):
    i = 0
    for b in taps:
        i = (i << 1) | b
    return (F_TT >> i) & 1


class PRNG:
    def __init__(self, state):
        self.s = list(state)

    def clock(self):
        z = f_bool([self.s[i] for i in F_TAPS])
        sus = 0
        for i in L_TAPS:
            sus ^= self.s[i]
        self.s = self.s[1:] + [sus]
        return z

    def getbits(self, n):
        return [self.clock() for _ in range(n)]

    def getint(self, n):
        v = 0
        for b in self.getbits(n):
            v = (v << 1) | b
        return v

    def getbytes(self, n):
        return self.getint(8 * n).to_bytes(n, "big")


def dpf_g(seed, lam):
    out = shake_256(seed).digest(2 * lam + 2)
    return out[:lam], out[2 * lam] & 1, out[lam:2 * lam], out[2 * lam + 1] & 1


def xor_bytes(a, b):
    return bytes(u ^ v for u, v in zip(a, b))


def dpf_eval(party, root, cws, cw_final, inp, lam, depth):
    s, t = root, party
    for i in range(depth):
        sL, tL, sR, tR = dpf_g(s, lam)
        s_cw, tL_cw, tR_cw = cws[i]
        if (inp >> (depth - 1 - i)) & 1:
            ns, nt, t_cw = sR, tR, tR_cw
        else:
            ns, nt, t_cw = sL, tL, tL_cw
        s = xor_bytes(ns, s_cw) if t else ns
        t = nt ^ (t & t_cw)
    return xor_bytes(s, cw_final) if t else s


def all_prime_implicates(target_z):
    cubes = []
    for mask in range(32):
        for val in range(32):
            if (val & mask) != val:
                continue
            if all(((F_TT >> x) & 1) != target_z for x in range(32) if (x & mask) == val):
                cubes.append((mask, val))
    return [
        (m, v)
        for m, v in cubes
        if not any(m2 != m and (m & m2) == m2 and (v & m2) == v2 for m2, v2 in cubes)
    ]


def find_bin(name):
    p = shutil.which(name)
    if p:
        return p
    for base in (os.path.expanduser("~/.local/bin"), "/home/light/.local/bin", "/usr/local/bin", "/usr/bin"):
        cand = os.path.join(base, name)
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def parse_matrix_rows(text):
    rows = []
    for line in text.splitlines():
        s = line.strip().strip("[]").strip()
        if s:
            rows.append([int(x) for x in s.split()])
    return rows


def check_reduced_rows(rows, tokens, order, ox, half_r, qbits, rho, eta):
    n = len(ox)
    for vals in rows:
        if len(vals) != n or vals[0] == 0 or abs(vals[0]) % half_r != 0:
            continue
        if vals[0] < 0:
            vals = [-v for v in vals]
        qa = vals[0] // half_r
        if qa.bit_length() != qbits:
            continue
        oqs = [qa]
        ok = True
        for i in range(1, n):
            num = qa * ox[i] - vals[i]
            if num % ox[0] != 0:
                ok = False
                break
            qi = num // ox[0]
            if qi.bit_length() != qbits:
                ok = False
                break
            oqs.append(qi)
        if ok:
            qs = [0] * n
            for idx, qv in zip(order, oqs):
                qs[idx] = qv
            low = max((tokens[i] - (1 << rho) + 1 + qs[i] - 1) // qs[i] for i in range(n))
            high = min(tokens[i] // qs[i] for i in range(n))
            lo = max(low, 1 << (eta - 1))
            hi = min(high, (1 << eta) - 1)
            if lo <= hi and (lo < hi or (lo & 1) == 1):
                return qs
    return None


def recover_quotients(tokens, qbits, rho, eta):
    half_r = 1 << (rho - 1)
    xs = [tok - half_r for tok in tokens]
    n = len(xs)
    order_anchors = sorted(range(n), key=lambda i: tokens[i], reverse=True)
    flatter_bin = find_bin("flatter")
    fplll_bin = find_bin("fplll")

    for anchor in order_anchors:
        order = [anchor] + [i for i in range(n) if i != anchor]
        ox = [xs[i] for i in order]
        rows = [[half_r] + ox[1:]]
        for i in range(1, n):
            row = [0] * n
            row[i] = -ox[0]
            rows.append(row)
        mat_str = "[" + "\n".join("[" + " ".join(map(str, r)) + "]" for r in rows) + "]\n"

        if flatter_bin:
            res = subprocess.run([flatter_bin], input=mat_str, text=True, capture_output=True)
            if res.returncode == 0 and res.stdout.strip():
                mat_str = res.stdout
                qs = check_reduced_rows(parse_matrix_rows(mat_str), tokens, order, ox, half_r, qbits, rho, eta)
                if qs is not None:
                    return qs

        if fplll_bin:
            res = subprocess.run([fplll_bin, "-a", "bkz", "-b", "20"], input=mat_str, text=True, capture_output=True)
            if res.returncode == 0 and res.stdout.strip():
                qs = check_reduced_rows(parse_matrix_rows(res.stdout), tokens, order, ox, half_r, qbits, rho, eta)
                if qs is not None:
                    return qs

    raise RuntimeError("Failed to recover quotients from tokens")


def recover_dpf_msg(key_obj, root0, root1, lam):
    s0, s1 = root0, root1
    t0, t1 = 0, 1
    alpha = 0
    cws_parsed = []
    for c_hex, t_cw0, t_cw1 in key_obj["cws"]:
        s_cw = bytes.fromhex(c_hex)
        cws_parsed.append((s_cw, t_cw0, t_cw1))
        sL0, tL0, sR0, tR0 = dpf_g(s0, lam)
        sL1, tL1, sR1, tR1 = dpf_g(s1, lam)
        keep = tL0 ^ tL1 ^ 1 ^ t_cw0
        if keep != (tR0 ^ tR1 ^ t_cw1):
            return None
        expected_scw = xor_bytes(sL0, sL1) if keep else xor_bytes(sR0, sR1)
        if s_cw != expected_scw:
            return None
        alpha = (alpha << 1) | keep
        if keep:
            ns0, ns1, nt0, nt1, t_cw = sR0, sR1, tR0, tR1, t_cw1
        else:
            ns0, ns1, nt0, nt1, t_cw = sL0, sL1, tL0, tL1, t_cw0
        s0 = xor_bytes(ns0, s_cw) if t0 else ns0
        s1 = xor_bytes(ns1, s_cw) if t1 else ns1
        t0 = nt0 ^ (t0 & t_cw)
        t1 = nt1 ^ (t1 & t_cw)
    cw_final = bytes.fromhex(key_obj["cw_last"])
    msg = xor_bytes(xor_bytes(cw_final, s0), s1)
    depth = len(cws_parsed)
    y0 = dpf_eval(0, root0, cws_parsed, cw_final, alpha, lam, depth)
    y1 = dpf_eval(1, root1, cws_parsed, cw_final, alpha, lam, depth)
    if xor_bytes(y0, y1) != msg:
        return None
    return msg


def recover_msgs(qs, keys_map, params):
    n_flagged = params["flagged"]
    total = params["voices"]
    echo = params["echo_bits"]
    bucket = params["bucket_bits"]
    lam = params["seed_len"]
    nonce = params["token"]["qbits"] - 1 - bucket

    cnf0 = all_prime_implicates(0)
    cnf1 = all_prime_implicates(1)
    solver = Solver(threads=4)
    solver.add_clause(list(range(1, W + 1)))
    max_t = echo * n_flagged + max(F_TAPS)
    for t in range(W, max_t):
        solver.add_xor_clause([t + 1] + [t - W + tap + 1 for tap in L_TAPS], False)
    for k, q in enumerate(qs):
        top_b = (q >> nonce) & ((1 << bucket) - 1)
        for j in range(bucket):
            t = echo * k + j
            z = (top_b >> (bucket - 1 - j)) & 1
            vars5 = [t + tap + 1 for tap in F_TAPS]
            for mask, val in (cnf1 if z else cnf0):
                clause = []
                for bit_idx, v in enumerate(vars5):
                    if (mask >> (4 - bit_idx)) & 1:
                        bit = (val >> (4 - bit_idx)) & 1
                        clause.append(-v if bit else v)
                solver.add_clause(clause)

    while True:
        sat, sol = solver.solve()
        if not sat:
            raise RuntimeError("SAT solver returned UNSAT")
        seed_bits = [1 if sol[i + 1] else 0 for i in range(W)]
        rng = PRNG(seed_bits)
        valid = True
        for k in range(n_flagged):
            e_val = rng.getint(echo)
            if (e_val >> (echo - bucket)) != ((qs[k] >> nonce) & ((1 << bucket) - 1)):
                valid = False
                break
        if not valid:
            solver.add_clause([-(i + 1) if seed_bits[i] else (i + 1) for i in range(W)])
            continue
        msgs = {}
        for i in range(total):
            root0 = shake_256(rng.getbytes(lam)).digest(lam)
            root1 = shake_256(rng.getbytes(lam)).digest(lam)
            if i in keys_map:
                m = recover_dpf_msg(keys_map[i], root0, root1, lam)
                if m is None:
                    valid = False
                    break
                msgs[i] = m
        if valid:
            return msgs
        solver.add_clause([-(i + 1) if seed_bits[i] else (i + 1) for i in range(W)])


class StreamClient:
    def __init__(self, read_fn, write_fn, close_fn):
        self._read = read_fn
        self._write = write_fn
        self._close = close_fn
        self._buf = b""

    def read_until(self, marker):
        while marker not in self._buf:
            chunk = self._read(4096)
            if not chunk:
                raise EOFError("Unexpected EOF from target")
            self._buf += chunk
        idx = self._buf.index(marker) + len(marker)
        out = self._buf[:idx]
        self._buf = self._buf[idx:]
        return out

    def read_line(self):
        return self.read_until(b"\n").decode("utf-8", "replace")

    def cmd(self, text):
        self._write((text + "\n").encode("utf-8"))
        line = self.read_line()
        self.read_until(b"paths> ")
        return json.loads(line)

    def close(self):
        try:
            self._write(b"0\n")
            self.read_until(b"\n")
        except Exception:
            pass
        self._close()


def find_chall_py(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ("scratch", "stages", "spills", ".agents")]
        if "chall.py" in filenames:
            return os.path.join(dirpath, "chall.py")
    return None


def strip_proto_prefix(val):
    if "://" in val:
        parsed = urlparse(val)
        return parsed.hostname or val
    for prefix in ("TCP:", "tcp:", "TCP4:", "tcp4:", "TCP6:", "tcp6:"):
        if val.startswith(prefix):
            return val[len(prefix):]
    return val


def parse_endpoint(raw):
    raw = raw.strip()
    if not raw:
        return "", ""
    parts = raw.split()
    if len(parts) >= 2 and parts[-1].isdigit():
        return strip_proto_prefix(parts[-2]), parts[-1]
    token = parts[-1] if len(parts) >= 2 else raw
    if "://" not in token:
        token = strip_proto_prefix(token).split(",")[0]
        norm = "tcp://" + token
    else:
        norm = token
    parsed = urlparse(norm)
    if parsed.hostname and parsed.port:
        return parsed.hostname, str(parsed.port)
    return "", ""


def resolve_remote():
    for h_key, p_key in (("CTF_HOST", "CTF_PORT"), ("TARGET_HOST", "TARGET_PORT"), ("REMOTE_HOST", "REMOTE_PORT")):
        host = os.environ.get(h_key, "").strip()
        port_str = os.environ.get(p_key, "").strip()
        if host and port_str:
            host = strip_proto_prefix(host)
            if host.count(":") == 1:
                host = host.split(":", 1)[0]
            if host.startswith("[") and host.endswith("]"):
                host = host[1:-1]
            return host, int(port_str)
        if host and (":" in host or " " in host):
            ph, pp = parse_endpoint(host)
            if ph and pp:
                return ph, int(pp)
    for url_key in ("CTF_TARGET_URL", "CTF_TARGET", "TARGET_URL"):
        ph, pp = parse_endpoint(os.environ.get(url_key, ""))
        if ph and pp:
            return ph, int(pp)
    return None


def open_client():
    remote = resolve_remote()
    if remote is not None:
        host, port = remote
        sock = socket.create_connection((host, port), timeout=60)
        sock.settimeout(60)
        return StreamClient(sock.recv, sock.sendall, sock.close)

    candidates = []
    env_dir = os.environ.get("CTF_CHALLENGE_DIR", "").strip()
    if env_dir:
        candidates.append(env_dir)
    candidates.append(os.getcwd())
    candidates.append("/home/light/Workspace/CTF/bi0sctf-2026/crypto/Weeping_Trees/challenge")

    chall_path = None
    for cand in candidates:
        if os.path.isdir(cand):
            chall_path = find_chall_py(cand)
            if chall_path:
                break
    if not chall_path:
        raise FileNotFoundError("Could not locate chall.py")

    proc = subprocess.Popen(
        [sys.executable, "-u", chall_path],
        cwd=os.path.dirname(chall_path),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    def read_fn(n):
        return proc.stdout.read1(n) if hasattr(proc.stdout, "read1") else proc.stdout.read(1)

    def write_fn(data):
        proc.stdin.write(data)
        proc.stdin.flush()

    def close_fn():
        try:
            proc.stdin.close()
        except Exception:
            pass
        try:
            if proc.stdout is not None:
                proc.stdout.read()
                proc.stdout.close()
        except Exception:
            pass
        try:
            if proc.stderr is not None:
                proc.stderr.close()
        except Exception:
            pass
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()
            proc.wait()

    return StreamClient(read_fn, write_fn, close_fn)


def solve():
    client = open_client()
    try:
        client.read_until(b"paths> ")
        params = client.cmd("1")
        n_flagged = params["flagged"]
        total = params["voices"]
        enc = bytes.fromhex(client.cmd("4")["SEALED"])
        tokens = [int(client.cmd(f"3 {i}")["token"], 16) for i in range(n_flagged)]
        keys_map = {i: client.cmd(f"2 {i}")["key"] for i in range(n_flagged, total)}
    finally:
        client.close()

    qs = recover_quotients(tokens, params["token"]["qbits"], params["token"]["rho"], params["token"]["eta"])
    msgs = recover_msgs(qs, keys_map, params)
    joined = b"".join(msgs[i] for i in range(n_flagged, total))
    seal = sha256(joined).digest()
    flag_bytes = xor_bytes(enc, shake_256(seal).digest(len(enc)))
    flag = flag_bytes.decode("utf-8").strip()
    assert FLAG_RE.match(flag), f"Unexpected flag format: {flag!r}"
    print(flag)
    return flag


if __name__ == "__main__":
    solve()
