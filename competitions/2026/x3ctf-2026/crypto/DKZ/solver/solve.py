import ast
import hashlib
import os
import re
import subprocess
import sympy
from Crypto.Cipher import AES


def load_params(params_path):
    with open(params_path, "r") as f:
        text = f.read()
    vals = {}
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("n="):
            expr = line.split("=", 1)[1].strip()
            m = re.fullmatch(r"next_prime\(2\*\*(\d+)\)", expr)
            if m:
                vals["n"] = int(sympy.nextprime(2 ** int(m.group(1))))
            else:
                m2 = re.fullmatch(r"next_prime\((\d+)\)", expr)
                vals["n"] = int(sympy.nextprime(int(m2.group(1)))) if m2 else int(expr)
        elif line.startswith("q="):
            expr = line.split("=", 1)[1].strip()
            m = re.fullmatch(r"next_prime\(2\*\*(\d+)\)", expr)
            if m:
                vals["q"] = int(sympy.nextprime(2 ** int(m.group(1))))
            else:
                m2 = re.fullmatch(r"next_prime\((\d+)\)", expr)
                vals["q"] = int(sympy.nextprime(int(m2.group(1)))) if m2 else int(expr)
        elif line.startswith("p="):
            vals["p"] = int(line.split("=", 1)[1].strip())
    return vals["n"], vals["q"], vals["p"]


def load_out(out_path):
    with open(out_path, "r") as f:
        text = f.read()
    H = e = iv = ct = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("H="):
            H = ast.literal_eval(line[2:])
        elif line.startswith("e="):
            e = ast.literal_eval(line[2:])
        elif line.startswith("iv="):
            m = re.search(r"bytes\.fromhex\(['\"]([0-9a-fA-F]+)['\"]\)", line)
            iv = bytes.fromhex(m.group(1))
        elif line.startswith("ct="):
            m = re.search(r"bytes\.fromhex\(['\"]([0-9a-fA-F]+)['\"]\)", line)
            ct = bytes.fromhex(m.group(1))
    return H, e, iv, ct


def poly_mul_cyc(a, b, n, mod):
    res = [0] * n
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            res[(i + j) % n] += ai * bj
    if mod:
        return [v % mod for v in res]
    return res


def poly_add_cyc(a, b, mod):
    if mod:
        return [(x + y) % mod for x, y in zip(a, b)]
    return [x + y for x, y in zip(a, b)]


def apply_aut(poly, k, n):
    res = [0] * n
    for i, c in enumerate(poly):
        res[(i * k) % n] += c
    return res


def poly_mod_phi_to_K(poly, reps, q):
    a0 = poly[0]
    return [(poly[r] - a0) % q for r in reps]


def poly_trim(a, mod):
    res = [x % mod for x in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_mul_mod(a, b, mod):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    return poly_trim(res, mod)


def poly_sub_mod(a, b, mod):
    L = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % mod for i in range(L)]
    return poly_trim(res, mod)


def poly_divmod_mod(a, b, mod):
    a = list(a)
    b = poly_trim(b, mod)
    if len(a) < len(b):
        return [], a
    inv_lc = pow(b[-1], -1, mod)
    q_poly = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        deg_diff = len(a) - len(b)
        coeff = (a[-1] * inv_lc) % mod
        q_poly[deg_diff] = coeff
        for i, bi in enumerate(b):
            a[deg_diff + i] = (a[deg_diff + i] - coeff * bi) % mod
        a = poly_trim(a, mod)
    return poly_trim(q_poly, mod), a


def poly_inv_cyc(a, n, p):
    mod_poly = [-1 % p] + [0] * (n - 1) + [1]
    r0, r1 = mod_poly, poly_trim(a, p)
    t0, t1 = [], [1]
    while r1:
        q_poly, r2 = poly_divmod_mod(r0, r1, p)
        t2 = poly_sub_mod(t0, poly_mul_mod(q_poly, t1, p), p)
        r0, r1 = r1, r2
        t0, t1 = t1, t2
    if len(r0) != 1:
        return None
    inv0 = pow(r0[0], -1, p)
    res = [(c * inv0) % p for c in t0]
    return res + [0] * (n - len(res))


def center_list(lst, q):
    half = q // 2
    return [v - q if v > half else v for v in lst]


def solve():
    base_dir = os.environ.get("CTF_CHALLENGE_DIR", "/home/light/Downloads/bqa-trash/web-verify/ws-w26-crypto/crypto/DKZ")
    chal_dir = os.path.join(base_dir, "challenge") if os.path.exists(os.path.join(base_dir, "challenge", "out.py")) else base_dir
    n, q, p = load_params(os.path.join(chal_dir, "params.sage"))
    H_quat, e_quat, iv, ct = load_out(os.path.join(chal_dir, "out.py"))

    NH = [0] * n
    for comp in H_quat:
        sq = poly_mul_cyc(comp, comp, n, q)
        NH = poly_add_cyc(NH, sq, q)

    d = 4
    m = (n - 1) // d
    g_aut = int(sympy.primitive_root(n))
    gen_h = pow(g_aut, m, n)
    H_sub = [pow(gen_h, i, n) for i in range(d)]
    reps = [pow(g_aut, j, n) for j in range(m)]
    orbits = [[(r * h) % n for h in H_sub] for r in reps]

    H_K = [1] + [0] * (n - 1)
    for k in H_sub:
        H_K = poly_mul_cyc(H_K, apply_aut(NH, k, n), n, q)

    M_rows = []
    for orb in orbits:
        prod = [0] * n
        for idx in orb:
            for i, val in enumerate(H_K):
                prod[(i + idx) % n] += val
        prod = [v % q for v in prod]
        M_rows.append(poly_mod_phi_to_K(prod, reps, q))

    lat_lines = ["["]
    for j in range(m):
        row = [1 if i == j else 0 for i in range(m)] + M_rows[j]
        lat_lines.append("[" + " ".join(str(v) for v in row) + "]")
    for j in range(m):
        row = [0] * m + [q if i == j else 0 for i in range(m)]
        lat_lines.append("[" + " ".join(str(v) for v in row) + "]")
    lat_lines.append("]")
    lat_str = "\n".join(lat_lines) + "\n"

    env = dict(os.environ)
    env["OPENBLAS_NUM_THREADS"] = "1"
    res = subprocess.run(["flatter"], input=lat_str, capture_output=True, text=True, env=env, check=True)

    rows = []
    for line in res.stdout.splitlines():
        line = line.strip().strip("[] ")
        if line:
            rows.append([int(x) for x in line.split()])

    rows.sort(key=lambda r: sum(x * x for x in r))

    flag = None
    for row in rows[:10]:
        u_coords = row[:m]
        U0 = [0] * n
        for j, c in enumerate(u_coords):
            for idx in orbits[j]:
                U0[idx] = c
        U0_q = [c % q for c in U0]
        prod_H0 = center_list(poly_mul_cyc(U0_q, H_quat[0], n, q), q)
        if max(abs(c) for c in prod_H0) >= 2**50:
            continue
        for alpha in range(p):
            U_Z = [c + alpha for c in U0]
            U_p_inv = poly_inv_cyc(U_Z, n, p)
            if U_p_inv is None:
                continue
            U_q = [c % q for c in U_Z]
            msg_rec = []
            for comp in e_quat:
                ue = center_list(poly_mul_cyc(U_q, comp, n, q), q)
                ue_p = [c % p for c in ue]
                mp = poly_mul_cyc(U_p_inv, ue_p, n, p)
                msg_rec.append(mp)
            ok_forward = True
            for comp_e, comp_m in zip(e_quat, msg_rec):
                diff = [(ce - cm) % q for ce, cm in zip(comp_e, comp_m)]
                udiff = center_list(poly_mul_cyc(U_q, diff, n, q), q)
                if max(abs(v) for v in udiff) >= 2**55 or any(v % p != 0 for v in udiff):
                    ok_forward = False
                    break
            if not ok_forward:
                continue
            key = hashlib.sha256(str(msg_rec).encode()).digest()[:16]
            pt = AES.new(key, AES.MODE_OFB, iv=iv).decrypt(ct)
            try:
                s = pt.decode()
            except UnicodeDecodeError:
                continue
            if re.fullmatch(r"x3c\{[^}]+\}", s):
                flag = s
                break
        if flag:
            break

    assert flag is not None and re.fullmatch(r"x3c\{[^}]+\}", flag)
    print(flag)


if __name__ == "__main__":
    solve()
