import importlib.util
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import zipfile
from hashlib import sha256
from secrets import randbelow
from urllib.parse import urlparse

P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
A = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFC
B_CURVE = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5


def jdouble(x1, y1, z1):
    if z1 == 0 or y1 == 0:
        return (0, 1, 0)
    z1_2 = (z1 * z1) % P
    y1_2 = (y1 * y1) % P
    s = (4 * x1 * y1_2) % P
    m = (3 * (x1 - z1_2) * (x1 + z1_2)) % P
    x3 = (m * m - 2 * s) % P
    y3 = (m * (s - x3) - 8 * y1_2 * y1_2) % P
    z3 = (2 * y1 * z1) % P
    return (x3, y3, z3)


def jadd(p1, p2):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    if z1 == 0:
        return p2
    if z2 == 0:
        return p1
    z1_2 = (z1 * z1) % P
    z2_2 = (z2 * z2) % P
    u1 = (x1 * z2_2) % P
    u2 = (x2 * z1_2) % P
    s1 = (y1 * z2 * z2_2) % P
    s2 = (y2 * z1 * z1_2) % P
    if u1 == u2:
        if s1 != s2:
            return (0, 1, 0)
        return jdouble(x1, y1, z1)
    h = (u2 - u1) % P
    r = (s2 - s1) % P
    h2 = (h * h) % P
    h3 = (h * h2) % P
    u1h2 = (u1 * h2) % P
    x3 = (r * r - h3 - 2 * u1h2) % P
    y3 = (r * (u1h2 - x3) - s1 * h3) % P
    z3 = (h * z1 * z2) % P
    return (x3, y3, z3)


class ECPoint:
    __slots__ = ("x", "y", "inf")

    def __init__(self, x, y, inf=False):
        self.x = x
        self.y = y
        self.inf = inf

    def __add__(self, other):
        if self.inf:
            return other
        if other.inf:
            return self
        if self.x == other.x:
            if (self.y + other.y) % P == 0:
                return INF
            lam = (3 * self.x * self.x + A) * pow(2 * self.y, -1, P) % P
        else:
            lam = (other.y - self.y) * pow(other.x - self.x, -1, P) % P
        rx = (lam * lam - self.x - other.x) % P
        ry = (lam * (self.x - rx) - self.y) % P
        return ECPoint(rx, ry)

    def __sub__(self, other):
        if other.inf:
            return self
        return self + ECPoint(other.x, (-other.y) % P)

    def __rmul__(self, k):
        k %= Q
        if k == 0 or self.inf:
            return INF
        res = (0, 1, 0)
        addend = (self.x, self.y, 1)
        while k:
            if k & 1:
                res = jadd(res, addend)
            addend = jdouble(*addend)
            k >>= 1
        x, y, z = res
        if z == 0:
            return INF
        zinv = pow(z, -1, P)
        zinv2 = (zinv * zinv) % P
        return ECPoint((x * zinv2) % P, (y * zinv2 * zinv) % P)

    def __mul__(self, k):
        return self.__rmul__(k)

    def __eq__(self, other):
        if self.inf and other.inf:
            return True
        if self.inf != other.inf:
            return False
        return self.x == other.x and self.y == other.y


INF = ECPoint(0, 0, True)
G = ECPoint(GX, GY)

SHIM_CURVE_SRC = """
class Curve:
    def __init__(self, name, p, a, b, q, gx, gy):
        self.name = name
        self.p = p
        self.a = a
        self.b = b
        self.q = q
        self.gx = gx
        self.gy = gy

    def is_point_on_curve(self, pt):
        x, y = pt
        return (y * y - (x * x * x + self.a * x + self.b)) % self.p == 0


P256 = Curve(
    "P256",
    0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF,
    0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFC,
    0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B,
    0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551,
    0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
    0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
)

from .point import Point
P256.G = Point(P256.gx, P256.gy, curve=P256)
"""

SHIM_POINT_SRC = """
from .curve import P256


def _jdouble(x1, y1, z1, p):
    if z1 == 0 or y1 == 0:
        return (0, 1, 0)
    z1_2 = (z1 * z1) % p
    y1_2 = (y1 * y1) % p
    s = (4 * x1 * y1_2) % p
    m = (3 * (x1 - z1_2) * (x1 + z1_2)) % p
    x3 = (m * m - 2 * s) % p
    y3 = (m * (s - x3) - 8 * y1_2 * y1_2) % p
    z3 = (2 * y1 * z1) % p
    return (x3, y3, z3)


def _jadd(p1, p2, p):
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    if z1 == 0:
        return p2
    if z2 == 0:
        return p1
    z1_2 = (z1 * z1) % p
    z2_2 = (z2 * z2) % p
    u1 = (x1 * z2_2) % p
    u2 = (x2 * z1_2) % p
    s1 = (y1 * z2 * z2_2) % p
    s2 = (y2 * z1 * z1_2) % p
    if u1 == u2:
        if s1 != s2:
            return (0, 1, 0)
        return _jdouble(x1, y1, z1, p)
    h = (u2 - u1) % p
    r = (s2 - s1) % p
    h2 = (h * h) % p
    h3 = (h * h2) % p
    u1h2 = (u1 * h2) % p
    x3 = (r * r - h3 - 2 * u1h2) % p
    y3 = (r * (u1h2 - x3) - s1 * h3) % p
    z3 = (h * z1 * z2) % p
    return (x3, y3, z3)


class Point:
    def __init__(self, x, y, curve=P256, _inf=False):
        self.curve = curve
        self._inf = _inf
        if not _inf and not curve.is_point_on_curve((x, y)):
            raise ValueError(f"coordinates are not on curve <{curve.name}>")
        self.x = x
        self.y = y

    def __neg__(self):
        if self._inf:
            return self
        return Point(self.x, (-self.y) % self.curve.p, self.curve)

    def __add__(self, other):
        if self._inf:
            return other
        if other._inf:
            return self
        p = self.curve.p
        if self.x == other.x:
            if (self.y + other.y) % p == 0:
                return Point(0, 0, self.curve, _inf=True)
            lam = (3 * self.x * self.x + self.curve.a) * pow(2 * self.y, -1, p) % p
        else:
            lam = (other.y - self.y) * pow(other.x - self.x, -1, p) % p
        rx = (lam * lam - self.x - other.x) % p
        ry = (lam * (self.x - rx) - self.y) % p
        return Point(rx, ry, self.curve)

    def __sub__(self, other):
        if other._inf:
            return self
        return self + Point(other.x, (-other.y) % self.curve.p, self.curve)

    def __rmul__(self, k):
        k %= self.curve.q
        if k == 0 or self._inf:
            return Point(0, 0, self.curve, _inf=True)
        p = self.curve.p
        res = (0, 1, 0)
        addend = (self.x, self.y, 1)
        while k:
            if k & 1:
                res = _jadd(res, addend, p)
            addend = _jdouble(addend[0], addend[1], addend[2], p)
            k >>= 1
        x, y, z = res
        if z == 0:
            return Point(0, 0, self.curve, _inf=True)
        zinv = pow(z, -1, p)
        zinv2 = (zinv * zinv) % p
        return Point((x * zinv2) % p, (y * zinv2 * zinv) % p, self.curve)

    def __mul__(self, k):
        return self.__rmul__(k)

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        if self._inf and other._inf:
            return True
        if self._inf != other._inf:
            return False
        return self.x == other.x and self.y == other.y and self.curve.name == other.curve.name

    def __str__(self):
        if self._inf:
            return "<POINT AT INFINITY>"
        return f"X: 0x{self.x:x}\\nY: 0x{self.y:x}\\n(On curve <{self.curve.name}>)"

    def __repr__(self):
        return self.__str__()


Point.IDENTITY_ELEMENT = Point(0, 0, P256, _inf=True)
"""


def mat_inv_mod(mat, mod):
    n = len(mat)
    aug = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] % mod != 0), None)
        if piv is None:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        inv = pow(aug[col][col], -1, mod)
        aug[col] = [(v * inv) % mod for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                aug[r] = [(aug[r][c] - factor * aug[col][c]) % mod for c in range(2 * n)]
    return [row[n:] for row in aug]


def has_fast_lll_backend():
    return any(shutil.which(cmd) for cmd in ("fplll", "flatter", "gp"))


def lll_reduce(rows):
    for tool in ("fplll", "flatter"):
        tool_bin = shutil.which(tool)
        if tool_bin:
            try:
                txt = "[" + "\n".join("[" + " ".join(map(str, row)) + "]" for row in rows) + "]\n"
                proc = subprocess.run([tool_bin], input=txt, text=True, capture_output=True, check=True)
                parsed = [[int(v) for v in grp.split()] for grp in re.findall(r"\[([^\[\]]+)\]", proc.stdout)]
                if len(parsed) == len(rows):
                    return parsed
            except Exception:
                pass
    gp_bin = shutil.which("gp")
    if gp_bin:
        try:
            cols = list(zip(*rows))
            gp_mat = "[" + ";".join(",".join(str(v) for v in row) for row in cols) + "]"
            gp_code = f"M={gp_mat}; U=qflll(M); R=(M*U)~; for(i=1,matsize(R)[1], print(Vec(R[i,])));\n"
            proc = subprocess.run([gp_bin, "-q", "-f"], input=gp_code, text=True, capture_output=True, check=True)
            parsed = []
            for line in proc.stdout.splitlines():
                s = line.strip()
                if s.startswith("[") and s.endswith("]"):
                    parsed.append([int(v.strip()) for v in s[1:-1].split(",")])
            if len(parsed) == len(rows):
                return parsed
        except Exception:
            pass
    try:
        from fpylll import IntegerMatrix, LLL
        mat = IntegerMatrix.from_matrix(rows)
        LLL.Wrapper(mat)()
        return [[int(mat[r, c]) for c in range(mat.ncols)] for r in range(mat.nrows)]
    except Exception:
        pass
    import sympy as sp
    mat = sp.Matrix(rows).lll()
    return [[int(mat[r, c]) for c in range(mat.cols)] for r in range(mat.rows)]


def solve_poly_hnp(samples, deg, offset):
    r = deg + 1 - offset
    bound_half = 1 << 183
    fast = has_fast_lll_backend()
    if r == 5:
        m_schedule = (22, 26, 32, len(samples)) if fast else (21, 23, 26, len(samples))
    else:
        m_schedule = (18, 22, 28, len(samples)) if fast else (17, 19, 22, len(samples))
    chosen_idx = []
    seen_i = set()
    for idx, (i, e, _s) in enumerate(samples):
        if i not in seen_i and e % Q != 0:
            chosen_idx.append(idx)
            seen_i.add(i)
            if len(chosen_idx) == r:
                break
    if len(chosen_idx) < r:
        raise RuntimeError("Insufficient distinct parties for polynomial HNP")
    chosen_set = set(chosen_idx)
    rest_idx = [idx for idx in range(len(samples)) if idx not in chosen_set]
    for m in m_schedule:
        if m > len(samples) or m <= r:
            continue
        sub = [samples[idx] for idx in (chosen_idx + rest_idx[: m - r])]
        a_mat = [[(e * pow(i + 1, k + offset, Q)) % Q for k in range(r)] for i, e, _s in sub]
        a0_inv = mat_inv_mod(a_mat[:r], Q)
        if a0_inv is None:
            continue
        s0 = [s for _i, _e, s in sub[:r]]
        s1 = [s for _i, _e, s in sub[r:]]
        a1 = a_mat[r:]
        m1 = len(a1)
        m_mat = [[sum(a1[j][t] * a0_inv[t][c] for t in range(r)) % Q for c in range(r)] for j in range(m1)]
        w = [(s1[j] - sum(m_mat[j][c] * s0[c] for c in range(r))) % Q for j in range(m1)]
        wp = [(w[j] + sum(m_mat[j][c] * bound_half for c in range(r)) - bound_half) % Q for j in range(m1)]
        dim = m + 1
        rows = [[0] * dim for _ in range(dim)]
        for j in range(m1):
            rows[j][j] = Q
        for c in range(r):
            for j in range(m1):
                rows[m1 + c][j] = m_mat[j][c]
            rows[m1 + c][m1 + c] = 1
        for j in range(m1):
            rows[m][j] = wp[j]
        rows[m][m] = bound_half
        reduced = lll_reduce(rows)
        for row in reduced:
            last = row[-1]
            if abs(last) == bound_half:
                sign = 1 if last > 0 else -1
                k0 = [sign * row[m1 + c] + bound_half for c in range(r)]
                if all(0 <= kv < (1 << 184) for kv in k0):
                    rhs = [(s0[c] - k0[c]) % Q for c in range(r)]
                    coeffs = [sum(a0_inv[k][c] * rhs[c] for c in range(r)) % Q for k in range(r)]
                    ok = True
                    for i_chk, e_chk, s_chk in samples:
                        u_chk = i_chk + 1
                        val = sum(coeffs[k] * pow(u_chk, k + offset, Q) for k in range(r)) % Q
                        rem = (s_chk - e_chk * val) % Q
                        if rem >= (1 << 184):
                            ok = False
                            break
                    if ok:
                        return coeffs
    raise RuntimeError("Failed to recover polynomial coefficients via HNP lattice")


def find_chall_path():
    skip_dirs = {"scratch", "stages", ".git", "__pycache__", ".agents", "venv", ".venv"}
    roots = []
    env_dir = os.environ.get("CTF_CHALLENGE_DIR", "").strip()
    if env_dir and os.path.isdir(env_dir):
        roots.append(env_dir)
    cwd = os.getcwd()
    if os.path.isdir(cwd):
        roots.append(cwd)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.isdir(script_dir):
        roots.append(script_dir)
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if os.path.isfile(arg) and os.path.basename(arg) == "chall.py":
            return arg, None
        if os.path.isdir(arg):
            roots.insert(0, arg)
    uniq_roots = []
    seen_roots = set()
    for root in roots:
        real = os.path.realpath(root)
        if real not in seen_roots:
            seen_roots.add(real)
            uniq_roots.append(root)
    rel_candidates = (
        os.path.join("challenge", "board_of_directors", "src", "chall.py"),
        os.path.join("board_of_directors", "src", "chall.py"),
        os.path.join("src", "chall.py"),
        "chall.py",
    )
    for root in uniq_roots:
        for rel in rel_candidates:
            cand = os.path.join(root, rel)
            if os.path.isfile(cand) and os.path.isfile(os.path.join(os.path.dirname(cand), "dkg.py")):
                return cand, None
    for root in uniq_roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in skip_dirs]
            if "chall.py" in filenames and "dkg.py" in filenames:
                return os.path.join(dirpath, "chall.py"), None
    for root in uniq_roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in skip_dirs]
            for fn in filenames:
                if fn.endswith(".zip"):
                    zpath = os.path.join(dirpath, fn)
                    try:
                        with zipfile.ZipFile(zpath, "r") as zf:
                            names = zf.namelist()
                            if any(n.endswith("/chall.py") or n == "chall.py" for n in names):
                                tmp_dir = tempfile.TemporaryDirectory()
                                zf.extractall(tmp_dir.name)
                                for dp, _dn, fns in os.walk(tmp_dir.name):
                                    if "chall.py" in fns and "dkg.py" in fns:
                                        return os.path.join(dp, "chall.py"), tmp_dir
                                tmp_dir.cleanup()
                    except Exception:
                        pass
    raise FileNotFoundError("Could not locate chall.py and no CTF_HOST/CTF_PORT provided")


def create_fastecdsa_shim():
    tmp_dir = tempfile.TemporaryDirectory()
    pkg_dir = os.path.join(tmp_dir.name, "fastecdsa")
    os.makedirs(pkg_dir, exist_ok=True)
    with open(os.path.join(pkg_dir, "__init__.py"), "w", encoding="utf-8") as f:
        f.write("")
    with open(os.path.join(pkg_dir, "curve.py"), "w", encoding="utf-8") as f:
        f.write(SHIM_CURVE_SRC)
    with open(os.path.join(pkg_dir, "point.py"), "w", encoding="utf-8") as f:
        f.write(SHIM_POINT_SRC)
    return tmp_dir


class LineClient:
    def __init__(self):
        self.sock = None
        self.rfile = None
        self.proc = None
        self.shim_dir = None
        self.zip_dir = None
        host = os.environ.get("CTF_HOST", "").strip()
        port = os.environ.get("CTF_PORT", "").strip()
        target_url = os.environ.get("CTF_TARGET_URL", "").strip()
        if (not host or not port) and target_url:
            parsed = urlparse(target_url if "://" in target_url else "tcp://" + target_url)
            if parsed.hostname and parsed.port:
                host = parsed.hostname
                port = str(parsed.port)
        if host and port:
            self.sock = socket.create_connection((host, int(port)), timeout=30)
            self.rfile = self.sock.makefile("r", encoding="utf-8")
        else:
            chall_path, zip_dir = find_chall_path()
            self.zip_dir = zip_dir
            env = os.environ.copy()
            if importlib.util.find_spec("fastecdsa") is None:
                self.shim_dir = create_fastecdsa_shim()
                prev_pp = env.get("PYTHONPATH", "")
                env["PYTHONPATH"] = self.shim_dir.name + (os.pathsep + prev_pp if prev_pp else "")
            self.proc = subprocess.Popen(
                [sys.executable, "-u", chall_path],
                cwd=os.path.dirname(chall_path),
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                text=True,
                env=env,
            )

    def request(self, obj):
        payload = json.dumps(obj) + "\n"
        if self.sock is not None:
            self.sock.sendall(payload.encode("utf-8"))
            line = self.rfile.readline()
        else:
            self.proc.stdin.write(payload)
            self.proc.stdin.flush()
            line = self.proc.stdout.readline()
        if not line:
            raise EOFError("Connection closed unexpectedly")
        return json.loads(line)

    def close(self):
        if self.rfile is not None:
            self.rfile.close()
        if self.sock is not None:
            self.sock.close()
        if self.proc is not None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=5)
            except Exception:
                self.proc.kill()
        if self.shim_dir is not None:
            self.shim_dir.cleanup()
        if self.zip_dir is not None:
            self.zip_dir.cleanup()


def tuple_str(fmt_fn, pts):
    return "(" + ", ".join(fmt_fn(p) for p in pts) + ")"


def detect_point_formatter(s10, x0, z0, w0, x0_p, z0_p, w0_p, e0):
    candidates = []
    try:
        from fastecdsa.curve import P256 as fast_p256
        from fastecdsa.point import Point as fast_point
        candidates.append(lambda p: repr(fast_point(p.x, p.y, curve=fast_p256)))
    except Exception:
        pass
    hex_fmts = (
        lambda v: f"0x{v:x}",
        lambda v: f"0x{v:064x}",
        lambda v: f"0x{v:X}",
        lambda v: f"0x{v:064X}",
        lambda v: f"{v:x}",
        lambda v: f"{v}",
    )
    curve_names = ("P256", "P-256", "secp256r1", "NIST P-256", "NIST P256", "p256")
    for cn in curve_names:
        candidates.append(
            lambda p, cn=cn: f'X: 0x{p.x:x}\nY: 0x{p.y:x}\n(Affine point on curve "{cn}")'
        )
        candidates.append(
            lambda p, cn=cn: f"X: 0x{p.x:x}\nY: 0x{p.y:x}\n(Affine point on curve {cn})"
        )
        candidates.append(
            lambda p, cn=cn: f"X: 0x{p.x:x}\nY: 0x{p.y:x}\n(Affine point on curve <{cn}>)"
        )
    for hfmt in hex_fmts:
        for sep_xy in ("\n", " "):
            for sep_yc in ("\n", " \n", " "):
                for cname in curve_names:
                    for tail in ("", "\n"):
                        candidates.append(
                            lambda p, hf=hfmt, s1=sep_xy, s2=sep_yc, cn=cname, tl=tail: (
                                f"X: {hf(p.x)}{s1}Y: {hf(p.y)}{s2}(On curve <{cn}>){tl}"
                            )
                        )
            candidates.append(lambda p, hf=hfmt, s1=sep_xy: f"X: {hf(p.x)}{s1}Y: {hf(p.y)}")
    candidates.extend([
        lambda p: f"({hex(p.x)}, {hex(p.y)})",
        lambda p: f"({p.x}, {p.y})",
    ])
    pts = (s10, x0, z0, w0, x0_p, z0_p, w0_p)
    for fn in candidates:
        h = int.from_bytes(sha256(tuple_str(fn, pts).encode()).digest(), "big") % Q
        if h == e0:
            return fn
    raise RuntimeError("Could not match fastecdsa Point.__repr__ format")


def main():
    client = LineClient()
    try:
        samples_x = []
        samples_z = []
        last_votes = []
        for _ in range(10):
            resp = client.request({"option": "request_board_appeal"})
            last_votes = resp["votes"]
            for v in last_votes:
                i = v["i"]
                sh = v["share"]
                ei = sh["ei"]
                samples_x.append((i, ei, sh["xi_pprime"]))
                samples_z.append((i, ei, sh["zi_pprime"]))

        x_coeffs = solve_poly_hnp(samples_x, deg=4, offset=0)
        z_coeffs = solve_poly_hnp(samples_z, deg=4, offset=1)

        rec_x = [sum(x_coeffs[k] * pow(i + 1, k, Q) for k in range(5)) % Q for i in range(10)]
        rec_z = [sum(z_coeffs[k] * pow(i + 1, k + 1, Q) for k in range(4)) % Q for i in range(10)]

        parsed_last = []
        for v in last_votes:
            sh = v["share"]
            wx, wy = sh["Wi"]
            parsed_last.append((v["i"], ECPoint(wx, wy), sh["ei"], sh["xi_pprime"], sh["zi_pprime"]))

        r_pt = None
        s10 = None
        for idx_a in range(len(parsed_last)):
            for idx_b in range(idx_a + 1, len(parsed_last)):
                i0, w0, _, _, _ = parsed_last[idx_a]
                i1, w1, _, _, _ = parsed_last[idx_b]
                det = (rec_x[i0] * rec_z[i1] - rec_x[i1] * rec_z[i0]) % Q
                if det != 0:
                    inv_det = pow(det, -1, Q)
                    r_pt = (inv_det * rec_z[i1]) * w0 - (inv_det * rec_z[i0]) * w1
                    s10 = (inv_det * rec_x[i0]) * w1 - (inv_det * rec_x[i1]) * w0
                    break
            if r_pt is not None:
                break

        if r_pt is None or s10 is None:
            raise RuntimeError("Failed to solve 2x2 EC system for R and S10")

        for i_v, w_v, _, _, _ in parsed_last:
            if rec_x[i_v] * r_pt + rec_z[i_v] * s10 != w_v:
                raise RuntimeError("EC share verification mismatch")

        i0, w0, e0, xpp0, zpp0 = parsed_last[0]
        x0 = rec_x[i0] * G
        z0 = rec_z[i0] * G
        x0_p = xpp0 * G - e0 * x0
        z0_p = zpp0 * G - e0 * z0
        w0_p = xpp0 * r_pt + zpp0 * s10 - e0 * w0
        fmt_fn = detect_point_formatter(s10, x0, z0, w0, x0_p, z0_p, w0_p, e0)

        used = {item[0] for item in parsed_last}
        target_i = next(i for i in range(10) if i not in used)
        xk = rec_x[target_i]
        zk = rec_z[target_i]
        xk_pt = xk * G
        zk_pt = zk * G
        wk_pt = xk * r_pt + zk * s10
        xk_p = randbelow(Q - 1) + 1
        zk_p = randbelow(Q - 1) + 1
        xk_p_pt = xk_p * G
        zk_p_pt = zk_p * G
        wk_p_pt = xk_p * r_pt + zk_p * s10
        ek = int.from_bytes(
            sha256(tuple_str(fmt_fn, (s10, xk_pt, zk_pt, wk_pt, xk_p_pt, zk_p_pt, wk_p_pt)).encode()).digest(),
            "big",
        ) % Q
        xk_pp = (xk_p + ek * xk) % Q
        zk_pp = (zk_p + ek * zk) % Q

        forged_share = {
            "i": target_i,
            "share": {
                "Wi": [wk_pt.x, wk_pt.y],
                "ei": ek,
                "xi_pprime": xk_pp,
                "zi_pprime": zk_pp,
            },
        }
        payload_shares = last_votes + [forged_share]
        res = client.request({"option": "unanimous_approval", "decryption_shares": payload_shares})
        token = res["decrypted_token"]
        assert re.fullmatch(r"^bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}$", token), f"Unexpected token: {token}"
        print(token)
    finally:
        client.close()


if __name__ == "__main__":
    main()
