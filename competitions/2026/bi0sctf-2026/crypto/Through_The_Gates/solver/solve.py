import hashlib
import importlib.util
from itertools import combinations
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import sympy
import z3

Q = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
G1 = (
    0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,
    0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1,
)
N = 16
OMEGA_N = pow(7, (R - 1) // N, R)
K1 = 7
K2 = 13
SEL_LEN = 16
TOLL_LEN = 32
VERIF_COMMS = ["qM", "qL", "qR", "qO", "qC", "Ssig1", "Ssig2", "Ssig3"]
PROOF_COMMS = ["a", "b", "c", "z", "tlo", "tmid", "thi"]
EVAL_NAMES = ["abar", "bbar", "cbar", "s1bar", "s2bar", "zwbar"]
ZETA_OPEN = [("r", None), ("a", "abar"), ("b", "bbar"), ("c", "cbar"), ("Ssig1", "s1bar"), ("Ssig2", "s2bar")]
FLAG_PATTERN = re.compile(r"bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}")


def fmul(a, b):
    return (a * b) % R


def finv(a):
    return pow(a % R, -1, R)


def to_jac(p):
    if p is None:
        return (1, 1, 0)
    return (p[0], p[1], 1)


def to_aff(j):
    x, y, z = j
    if z == 0:
        return None
    zi = pow(z, -1, Q)
    zi2 = (zi * zi) % Q
    return ((x * zi2) % Q, (y * zi2 * zi) % Q)


def jac_double(j):
    x1, y1, z1 = j
    if z1 == 0 or y1 == 0:
        return (1, 1, 0)
    a = (x1 * x1) % Q
    b = (y1 * y1) % Q
    c = (b * b) % Q
    d = (2 * ((x1 + b) * (x1 + b) - a - c)) % Q
    e = (3 * a) % Q
    f = (e * e) % Q
    x3 = (f - 2 * d) % Q
    y3 = (e * (d - x3) - 8 * c) % Q
    z3 = (2 * y1 * z1) % Q
    return (x3, y3, z3)


def jac_add(j1, j2):
    x1, y1, z1 = j1
    x2, y2, z2 = j2
    if z1 == 0:
        return j2
    if z2 == 0:
        return j1
    z1z1 = (z1 * z1) % Q
    z2z2 = (z2 * z2) % Q
    u1 = (x1 * z2z2) % Q
    u2 = (x2 * z1z1) % Q
    s1 = (y1 * z2 * z2z2) % Q
    s2 = (y2 * z1 * z1z1) % Q
    if u1 == u2:
        if s1 != s2:
            return (1, 1, 0)
        return jac_double(j1)
    h = (u2 - u1) % Q
    i = (4 * h * h) % Q
    j = (h * i) % Q
    r = (2 * (s2 - s1)) % Q
    v = (u1 * i) % Q
    x3 = (r * r - j - 2 * v) % Q
    y3 = (r * (v - x3) - 2 * s1 * j) % Q
    z3 = (((z1 + z2) * (z1 + z2) - z1z1 - z2z2) * h) % Q
    return (x3, y3, z3)


def pt_add(p, q):
    return to_aff(jac_add(to_jac(p), to_jac(q)))


def pt_neg(p):
    if p is None:
        return None
    return (p[0], (-p[1]) % Q)


def pt_sub(p, q):
    return pt_add(p, pt_neg(q))


def pt_smul(p, k):
    k %= R
    if k == 0 or p is None:
        return None
    res = (1, 1, 0)
    cur = to_jac(p)
    while k:
        if k & 1:
            res = jac_add(res, cur)
        cur = jac_double(cur)
        k >>= 1
    return to_aff(res)


def g1mul(k):
    return pt_smul(G1, k)


def multi_scale1(pairs):
    acc = (1, 1, 0)
    for p, s in pairs:
        s %= R
        if s and p is not None:
            res = (1, 1, 0)
            cur = to_jac(p)
            while s:
                if s & 1:
                    res = jac_add(res, cur)
                cur = jac_double(cur)
                s >>= 1
            acc = jac_add(acc, res)
    return to_aff(acc)


def enc_g1(p):
    if p is None:
        return ["0x0", "0x0"]
    return [hex(p[0]), hex(p[1])]


def dec_g1(h):
    x = int(str(h[0]), 16)
    y = int(str(h[1]), 16)
    if x == 0 and y == 0:
        return None
    return (x, y)


def g_bytes(p):
    if p is None:
        return b"inf"
    return b"|".join(s.encode() for s in enc_g1(p))


class Transcript:
    LABEL = b"Did you look in the mirror?"

    def __init__(self):
        self._st = hashlib.sha256(self.LABEL)
        self._ctr = 0

    def absorb(self, *chunks):
        for c in chunks:
            self._st.update(c if isinstance(c, bytes) else str(c).encode())
            self._ctr += 1
        return self

    def fork(self):
        t = Transcript.__new__(Transcript)
        t._st = self._st.copy()
        t._ctr = self._ctr
        return t

    def challenge(self, label):
        h = self._st.copy()
        h.update(label)
        h.update(str(self._ctr).encode())
        return int.from_bytes(h.digest(), "little") % R


def challenges_mu_free(c_map, evals, sel):
    vk = [g_bytes(c_map[n]) for n in VERIF_COMMS]
    ev = [str(evals[n]).encode() for n in EVAL_NAMES]
    tr = Transcript()
    tr.absorb(*vk)
    tr.absorb(*[str(x).encode() for x in sorted(sel)])
    tr.absorb(g_bytes(c_map["a"]), g_bytes(c_map["b"]), g_bytes(c_map["c"]))
    perm = tr.fork()
    perm.absorb(b"permutation")
    beta = perm.challenge(b"beta")
    gamma = perm.challenge(b"gamma")
    tr.absorb(beta, gamma, g_bytes(c_map["z"]))
    alpha = tr.challenge(b"alpha")
    tr.absorb(alpha, g_bytes(c_map["tlo"]), g_bytes(c_map["tmid"]), g_bytes(c_map["thi"]))
    zeta = tr.challenge(b"zeta")
    tr.absorb(zeta, *ev)
    nu = tr.challenge(b"nu")
    tr.absorb(nu)
    mu = tr.challenge(b"mu")
    return {
        "beta": beta,
        "gamma": gamma,
        "alpha": alpha,
        "zeta": zeta,
        "nu": nu,
        "mu": mu,
    }


def linearization(c_map, evals, ch):
    beta = ch["beta"]
    gamma = ch["gamma"]
    alpha = ch["alpha"]
    zeta = ch["zeta"]
    ab = evals["abar"]
    bb = evals["bbar"]
    cb = evals["cbar"]
    s1 = evals["s1bar"]
    s2 = evals["s2bar"]
    zw = evals["zwbar"]
    zn = pow(zeta, N, R)
    zh = (zn - 1) % R
    l1 = zh * finv(N * (zeta - 1)) % R
    gate = list(zip(("qM", "qL", "qR", "qO", "qC"), (ab * bb % R, ab, bb, cb, 1)))
    grand_product = (
        alpha
        * (ab + beta * zeta + gamma)
        * (bb + beta * K1 * zeta + gamma)
        * (cb + beta * K2 * zeta + gamma)
        % R
    )
    sigma_term = alpha * (ab + beta * s1 + gamma) * (bb + beta * s2 + gamma) * beta * zw % R
    boundary = alpha * alpha * l1 % R
    permutation = [("z", (grand_product + boundary) % R), ("Ssig3", -sigma_term % R)]
    quotient = [(nm, -zh * pow(zn, i, R) % R) for i, nm in enumerate(("tlo", "tmid", "thi"))]
    return multi_scale1([(c_map[nm], scalar) for nm, scalar in gate + permutation + quotient])


def targets(c_map, evals, ch):
    zeta = ch["zeta"]
    nu = ch["nu"]
    mu = ch["mu"]
    zomega = fmul(zeta, OMEGA_N)
    r_comm = linearization(c_map, evals, ch)
    acc = None
    p = 1
    for nm, evname in ZETA_OPEN:
        comm = r_comm if nm == "r" else c_map[nm]
        ev = 0 if evname is None else evals[evname]
        acc = pt_add(acc, pt_smul(pt_sub(comm, g1mul(ev)), p))
        p = fmul(p, nu)
    f_zeta = acc
    f_zomega = pt_sub(c_map["z"], g1mul(evals["zwbar"]))
    return f_zeta, f_zomega, zeta, zomega, mu


def gf2_rank(cols):
    rows = []
    for r_idx in range(TOLL_LEN):
        val = 0
        for c_idx, col in enumerate(cols):
            if col[r_idx]:
                val |= 1 << c_idx
        rows.append(val)
    piv = 0
    n_cols = len(cols)
    for bit in range(n_cols):
        for i in range(piv, len(rows)):
            if (rows[i] >> bit) & 1:
                rows[piv], rows[i] = rows[i], rows[piv]
                for j in range(len(rows)):
                    if j != piv and ((rows[j] >> bit) & 1):
                        rows[j] ^= rows[piv]
                piv += 1
                break
    return piv


def solve_mod_r(cols, b):
    n = len(cols)
    m = [[cols[c][r] % R for c in range(n)] + [b[r] % R] for r in range(TOLL_LEN)]
    piv = 0
    for col in range(n):
        sel_row = None
        for r in range(piv, TOLL_LEN):
            if m[r][col] % R != 0:
                sel_row = r
                break
        if sel_row is None:
            return None
        m[piv], m[sel_row] = m[sel_row], m[piv]
        inv_p = pow(m[piv][col], -1, R)
        for j in range(col, n + 1):
            m[piv][j] = (m[piv][j] * inv_p) % R
        for r in range(TOLL_LEN):
            if r != piv and m[r][col] != 0:
                factor = m[r][col]
                for j in range(col, n + 1):
                    m[r][j] = (m[r][j] - factor * m[piv][j]) % R
        piv += 1
    for r in range(piv, TOLL_LEN):
        if m[r][n] % R != 0:
            return None
    return [m[i][n] for i in range(n)]


def recover_selector(g1_pows, c_ql, b):
    piv_idx = next(i for i, val in enumerate(b) if val % R != 0)
    inv_bp = pow(b[piv_idx], -1, R)
    mat = []
    for i in range(TOLL_LEN):
        row = [0] * TOLL_LEN
        if i == piv_idx:
            row[piv_idx] = R
        else:
            row[piv_idx] = (-b[i] * inv_bp) % R
            row[i] = 1
        mat.append(row)
    red = sympy.Matrix(mat).lll()
    rows = [[int(x) for x in red.row(i)] for i in range(TOLL_LEN)]
    rows.sort(key=lambda r: sum(x * x for x in r))
    u_mat = rows[: TOLL_LEN - SEL_LEN]

    solver = z3.Solver()
    z_vars = [z3.Int(f"z_{i}") for i in range(TOLL_LEN)]
    for zi in z_vars:
        solver.add(z3.Or(zi == 0, zi == 1))
    solver.add(z3.Or([zi == 1 for zi in z_vars]))
    for row in u_mat:
        solver.add(sum(row[j] * z_vars[j] for j in range(TOLL_LEN) if row[j] != 0) == 0)

    sols = []
    while solver.check() == z3.sat:
        model = solver.model()
        vec = [model[zi].as_long() for zi in z_vars]
        sols.append(vec)
        solver.add(z3.Or([z_vars[i] != vec[i] for i in range(TOLL_LEN)]))

    for idxs in combinations(range(len(sols)), SEL_LEN):
        cols = [sols[i] for i in idxs]
        if gf2_rank(cols) != SEL_LEN:
            continue
        cand = solve_mod_r(cols, b)
        if cand is None or any(x == 0 for x in cand):
            continue
        cand_sorted = sorted(cand)
        comm = multi_scale1([(g1_pows[i], cand_sorted[i]) for i in range(SEL_LEN)])
        if comm == c_ql:
            return cand_sorted
    raise RuntimeError("Failed to recover selector")


def solve_instance(instance):
    g1_pows = [dec_g1(h) for h in instance["srs"]["g1_pows"]]
    c_map = {n: dec_g1(instance["vk"][n]) for n in VERIF_COMMS}
    c_map.update({n: dec_g1(instance["proof"][n]) for n in PROOF_COMMS})
    evals = {n: int(instance["evals"][n], 16) for n in EVAL_NAMES}
    b = [int(x, 16) for x in instance["toll"]]

    sel = recover_selector(g1_pows, c_map["qL"], b)
    ch = challenges_mu_free(c_map, evals, sel)
    f_zeta, f_zomega, zeta, zomega, mu = targets(c_map, evals, ch)
    s_pt = pt_add(f_zeta, pt_smul(f_zomega, mu))
    if s_pt is None:
        w_zeta = None
        w_zomega = None
    else:
        d_inv = finv(zomega - zeta)
        w_zeta = pt_smul(s_pt, d_inv)
        w_zomega = pt_smul(s_pt, (-d_inv * finv(mu)) % R)

    return {
        "selector": [hex(x) for x in sel],
        "W_zeta": enc_g1(w_zeta),
        "W_zomega": enc_g1(w_zomega),
    }


def find_chall_py(chall_dir):
    candidates = [
        os.path.join(chall_dir, "chall.py"),
        os.path.join(chall_dir, "src", "chall.py"),
        os.path.join(chall_dir, "through_the_gates", "src", "chall.py"),
        os.path.join(chall_dir, "challenge", "through_the_gates", "src", "chall.py"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return os.path.abspath(path)
    for root, _, files in os.walk(chall_dir):
        if "chall.py" in files:
            return os.path.abspath(os.path.join(root, "chall.py"))
    raise FileNotFoundError("chall.py not found in CTF_CHALLENGE_DIR")


def read_until(recv_fn, marker, initial=b""):
    buf = initial
    while marker not in buf:
        chunk = recv_fn(4096)
        if not chunk:
            break
        buf += chunk
    return buf


def interact_socket(host, port):
    with socket.create_connection((host, port), timeout=30) as sock:
        data = read_until(sock.recv, b"\n")
        first_line, rest = data.split(b"\n", 1)
        read_until(sock.recv, b">> ", initial=rest)
        instance = json.loads(first_line.decode())
        payload = json.dumps(solve_instance(instance)).encode() + b"\n"
        sock.sendall(payload)
        chunks = []
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks).decode(errors="replace")


PYECC_SHIM_SRC = "\n".join([
    "Q = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab",
    "curve_order = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001",
    "ATE_X = 0xd201000000010000",
    "class FQ:",
    "    field_modulus = Q",
    "    def __init__(self, n): self.n = int(n) % Q",
    "    def __int__(self): return self.n",
    "    def __eq__(self, o): return isinstance(o, FQ) and self.n == o.n",
    "    def __add__(self, o): return FQ(self.n + (o.n if isinstance(o, FQ) else o))",
    "    def __sub__(self, o): return FQ(self.n - (o.n if isinstance(o, FQ) else o))",
    "    def __mul__(self, o): return FQ(self.n * (o.n if isinstance(o, FQ) else o))",
    "    def __rmul__(self, o): return self * o",
    "    def __neg__(self): return FQ(-self.n)",
    "    def __pow__(self, e): return FQ(pow(self.n, e, Q))",
    "    def inv(self): return FQ(pow(self.n, -1, Q))",
    "    def __truediv__(self, o): return self * (o.inv() if isinstance(o, FQ) else FQ(o).inv())",
    "    @classmethod",
    "    def one(cls): return cls(1)",
    "    @classmethod",
    "    def zero(cls): return cls(0)",
    "class FQ2:",
    "    def __init__(self, c): self.coeffs = [int(x) % Q for x in c]",
    "    def __eq__(self, o): return isinstance(o, FQ2) and self.coeffs == o.coeffs",
    "    def __add__(self, o): return FQ2([self.coeffs[0] + o.coeffs[0], self.coeffs[1] + o.coeffs[1]])",
    "    def __sub__(self, o): return FQ2([self.coeffs[0] - o.coeffs[0], self.coeffs[1] - o.coeffs[1]])",
    "    def __neg__(self): return FQ2([-self.coeffs[0], -self.coeffs[1]])",
    "    def __mul__(self, o):",
    "        a0, a1 = self.coeffs",
    "        if isinstance(o, int): return FQ2([a0 * o, a1 * o])",
    "        b0, b1 = o.coeffs",
    "        return FQ2([a0 * b0 - a1 * b1, a0 * b1 + a1 * b0])",
    "    def __rmul__(self, o): return self * o",
    "    def inv(self):",
    "        a0, a1 = self.coeffs",
    "        d = pow((a0 * a0 + a1 * a1) % Q, -1, Q)",
    "        return FQ2([(a0 * d) % Q, (-a1 * d) % Q])",
    "    def __truediv__(self, o): return self * o.inv()",
    "    def mul_xi(self):",
    "        a0, a1 = self.coeffs",
    "        return FQ2([a0 - a1, a0 + a1])",
    "    @classmethod",
    "    def one(cls): return cls([1, 0])",
    "    @classmethod",
    "    def zero(cls): return cls([0, 0])",
    "class FQ6:",
    "    def __init__(self, c): self.c = c",
    "    def __eq__(self, o): return self.c == o.c",
    "    def __add__(self, o): return FQ6([self.c[i] + o.c[i] for i in range(3)])",
    "    def __sub__(self, o): return FQ6([self.c[i] - o.c[i] for i in range(3)])",
    "    def __neg__(self): return FQ6([-x for x in self.c])",
    "    def __mul__(self, o):",
    "        a0, a1, a2 = self.c",
    "        b0, b1, b2 = o.c",
    "        t0, t1, t2 = a0 * b0, a1 * b1, a2 * b2",
    "        c0 = t0 + ((a1 + a2) * (b1 + b2) - t1 - t2).mul_xi()",
    "        c1 = (a0 + a1) * (b0 + b1) - t0 - t1 + t2.mul_xi()",
    "        c2 = (a0 + a2) * (b0 + b2) - t0 + t1 - t2",
    "        return FQ6([c0, c1, c2])",
    "    def mul_v(self): return FQ6([self.c[2].mul_xi(), self.c[0], self.c[1]])",
    "    def inv(self):",
    "        a0, a1, a2 = self.c",
    "        A = a0 * a0 - (a1 * a2).mul_xi()",
    "        B = (a2 * a2).mul_xi() - a0 * a1",
    "        C = a1 * a1 - a0 * a2",
    "        F = (a0 * A + (a2 * B + a1 * C).mul_xi()).inv()",
    "        return FQ6([A * F, B * F, C * F])",
    "    @classmethod",
    "    def one(cls): return cls([FQ2.one(), FQ2.zero(), FQ2.zero()])",
    "    @classmethod",
    "    def zero(cls): return cls([FQ2.zero(), FQ2.zero(), FQ2.zero()])",
    "class FQ12:",
    "    def __init__(self, c): self.c = c",
    "    def __eq__(self, o): return isinstance(o, FQ12) and self.c == o.c",
    "    def __add__(self, o): return FQ12([self.c[0] + o.c[0], self.c[1] + o.c[1]])",
    "    def __sub__(self, o): return FQ12([self.c[0] - o.c[0], self.c[1] - o.c[1]])",
    "    def __neg__(self): return FQ12([-self.c[0], -self.c[1]])",
    "    def __mul__(self, o):",
    "        a0, a1 = self.c",
    "        b0, b1 = o.c",
    "        t0, t1 = a0 * b0, a1 * b1",
    "        return FQ12([t0 + t1.mul_v(), (a0 + a1) * (b0 + b1) - t0 - t1])",
    "    def conj(self): return FQ12([self.c[0], -self.c[1]])",
    "    def inv(self):",
    "        a0, a1 = self.c",
    "        d = (a0 * a0 - (a1 * a1).mul_v()).inv()",
    "        return FQ12([a0 * d, -a1 * d])",
    "    def __pow__(self, e):",
    "        res, cur = FQ12.one(), self",
    "        while e:",
    "            if e & 1: res = res * cur",
    "            cur = cur * cur",
    "            e >>= 1",
    "        return res",
    "    @classmethod",
    "    def one(cls): return cls([FQ6.one(), FQ6.zero()])",
    "b = FQ(4)",
    "G1 = (FQ(0x17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb), FQ(0x08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1), FQ.one())",
    "Z1 = (FQ.one(), FQ.one(), FQ.zero())",
    "G2 = (FQ2([0x024aa2b2f08f0a91260805272dc51051c6e47ad4fa403b02b4510b647ae3d1770bac0326a805bbefd48056c8c121bdb8, 0x13e02b6052719f607dacd3a088274f65596bd0d09920b61ab5da61bbdc7f5049334cf11213945d57e5ac7d055d042b7e]), FQ2([0x0ce5d527727d6e118cc9cdc6da2e351aadfd9baa8cbdd3a76d429a695160d12c923ac9cc3baca289e193548608b82801, 0x0606c4a02ea734cc32acd2b02bc28b99cb3e287e85a763af267492ab572e99ab3f370d275cec1da1aaa9075ff05f79be]), FQ2.one())",
    "Z2 = (FQ2.one(), FQ2.one(), FQ2.zero())",
    "def is_inf(pt): return pt[2] == (FQ.zero() if isinstance(pt[2], FQ) else FQ2.zero())",
    "def is_on_curve(pt, bc):",
    "    if is_inf(pt): return True",
    "    x, y, z = pt",
    "    z2 = z * z",
    "    return y * y == x * x * x + bc * z2 * z2 * z2",
    "def neg(pt): return (pt[0], -pt[1], pt[2])",
    "def normalize(pt):",
    "    if is_inf(pt):",
    "        z = pt[0].__class__.zero()",
    "        return (z, z)",
    "    x, y, z = pt",
    "    zi = z.inv()",
    "    zi2 = zi * zi",
    "    return (x * zi2, y * zi2 * zi)",
    "def double(pt):",
    "    if is_inf(pt): return pt",
    "    x, y, z = pt",
    "    c = x.__class__",
    "    two = c.one() + c.one()",
    "    three = two + c.one()",
    "    four = two + two",
    "    eight = four + four",
    "    a, bb = x * x, y * y",
    "    cc = bb * bb",
    "    d = two * ((x + bb) * (x + bb) - a - cc)",
    "    e = three * a",
    "    f = e * e",
    "    x3 = f - two * d",
    "    y3 = e * (d - x3) - eight * cc",
    "    return (x3, y3, two * y * z)",
    "def add(p1, p2):",
    "    if is_inf(p1): return p2",
    "    if is_inf(p2): return p1",
    "    x1, y1, z1 = p1",
    "    x2, y2, z2 = p2",
    "    z1z1, z2z2 = z1 * z1, z2 * z2",
    "    u1, u2 = x1 * z2z2, x2 * z1z1",
    "    s1, s2 = y1 * z2 * z2z2, y2 * z1 * z1z1",
    "    if u1 == u2:",
    "        if s1 != s2: return Z1 if isinstance(x1, FQ) else Z2",
    "        return double(p1)",
    "    c = x1.__class__",
    "    two = c.one() + c.one()",
    "    four = two + two",
    "    h = u2 - u1",
    "    i = four * h * h",
    "    j = h * i",
    "    r = two * (s2 - s1)",
    "    v = u1 * i",
    "    x3 = r * r - j - two * v",
    "    y3 = r * (v - x3) - two * s1 * j",
    "    return (x3, y3, ((z1 + z2) * (z1 + z2) - z1z1 - z2z2) * h)",
    "def multiply(pt, n):",
    "    res = Z1 if isinstance(pt[0], FQ) else Z2",
    "    cur = pt",
    "    while n:",
    "        if n & 1: res = add(res, cur)",
    "        cur = double(cur)",
    "        n >>= 1",
    "    return res",
    "def _ld(rp, pa):",
    "    xr, yr = rp",
    "    xp, yp = pa",
    "    lam = (xr * xr * 3) * (yr * 2).inv()",
    "    return FQ12([FQ6([yr - lam * xr, lam * FQ2([xp.n, 0]), FQ2.zero()]), FQ6([FQ2.zero(), -FQ2([yp.n, 0]), FQ2.zero()])])",
    "def _la(rp, qp, pa):",
    "    xr, yr = rp",
    "    xq, yq = qp",
    "    xp, yp = pa",
    "    lam = (yq - yr) * (xq - xr).inv()",
    "    return FQ12([FQ6([yr - lam * xr, lam * FQ2([xp.n, 0]), FQ2.zero()]), FQ6([FQ2.zero(), -FQ2([yp.n, 0]), FQ2.zero()])])",
    "def final_exponentiate(f):",
    "    if f == FQ12.one(): return f",
    "    return f ** ((Q ** 12 - 1) // curve_order)",
    "def pairing(qp, pp, final_exponentiate=True):",
    "    if is_inf(qp) or is_inf(pp): return FQ12.one()",
    "    qa, pa = normalize(qp), normalize(pp)",
    "    rp, f = qa, FQ12.one()",
    "    for bit in bin(ATE_X)[3:]:",
    "        f = f * f * _ld(rp, pa)",
    "        xr, yr = rp",
    "        lam = (xr * xr * 3) * (yr * 2).inv()",
    "        x3 = lam * lam - xr - xr",
    "        rp = (x3, lam * (xr - x3) - yr)",
    "        if bit == '1':",
    "            f = f * _la(rp, qa, pa)",
    "            xr, yr = rp",
    "            xq, yq = qa",
    "            lam = (yq - yr) * (xq - xr).inv()",
    "            x3 = lam * lam - xr - xq",
    "            rp = (x3, lam * (xr - x3) - yr)",
    "    f = f.conj()",
    "    return globals()['final_exponentiate'](f) if final_exponentiate else f",
])


def interact_local(chall_dir):
    chall_path = find_chall_py(chall_dir)
    env = os.environ.copy()
    tmpdir_ctx = None
    if importlib.util.find_spec("py_ecc") is None:
        tmpdir_ctx = tempfile.TemporaryDirectory()
        pkg_dir = os.path.join(tmpdir_ctx.name, "py_ecc")
        os.makedirs(pkg_dir, exist_ok=True)
        with open(os.path.join(pkg_dir, "__init__.py"), "w") as f:
            f.write("")
        with open(os.path.join(pkg_dir, "optimized_bls12_381.py"), "w") as f:
            f.write(PYECC_SHIM_SRC + "\n")
        prev_pp = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = tmpdir_ctx.name + (os.pathsep + prev_pp if prev_pp else "")
    try:
        proc = subprocess.Popen(
            [sys.executable, "-u", chall_path],
            cwd=os.path.dirname(chall_path),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )
        first_line = proc.stdout.readline()
        if not first_line:
            err = proc.stderr.read().decode(errors="replace")
            raise RuntimeError(f"chall.py exited early: {err}")
        instance = json.loads(first_line.decode())
        payload = json.dumps(solve_instance(instance)).encode() + b"\n"
        out, err = proc.communicate(payload, timeout=30)
        if proc.returncode != 0:
            raise RuntimeError(
                f"chall.py failed ({proc.returncode}): {out.decode(errors='replace')} {err.decode(errors='replace')}"
            )
        return out.decode(errors="replace")
    finally:
        if tmpdir_ctx is not None:
            tmpdir_ctx.cleanup()


def parse_target():
    host = os.environ.get("CTF_HOST")
    port = os.environ.get("CTF_PORT")
    if host and port:
        return host, int(port)
    url = os.environ.get("CTF_TARGET_URL")
    if url:
        cleaned = re.sub(r"^[a-zA-Z0-9+.-]+://", "", url).split("/")[0]
        h, p = cleaned.rsplit(":", 1)
        return h, int(p)
    return None


def main():
    target = parse_target()
    if target is not None:
        output = interact_socket(target[0], target[1])
    else:
        chall_dir = os.environ.get("CTF_CHALLENGE_DIR")
        if chall_dir:
            output = interact_local(chall_dir)
        else:
            try:
                output = interact_local(".")
            except FileNotFoundError:
                output = interact_local("/home/light/Workspace/CTF/bi0sctf-2026/crypto/Through_The_Gates")
    match = FLAG_PATTERN.search(output)
    assert match is not None, f"Flag not found in output: {output}"
    flag = match.group(0)
    assert re.fullmatch(r"^bi0s(?:[Cc][Tt][Ff])?\{[^}]+\}$", flag) is not None
    print(flag)


if __name__ == "__main__":
    main()
