#!/usr/bin/env python3
import sys, time, pickle, pycryptosat
sys.path.append('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_9/script')
import phoenixAES
from test_fault_harness import key_expansion, aes_encrypt

# Load S-box clauses
with open('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Crypto/Crypto_Challenge_9/script/aes_cnf/sbox.pickle', 'rb') as f:
    sbox_data = pickle.load(f)

parsed_sbox = []
for bit_idx, bit_clauses in enumerate(sbox_data):
    bit_parsed = []
    for cl_str in bit_clauses:
        tokens = cl_str.split()
        in_lits = []
        out_sign = 1
        for tok in tokens:
            if 'x(' in tok:
                neg = tok.startswith('-')
                var_idx = int(tok[tok.index('(')+1 : tok.index(')')])
                in_lits.append((var_idx, -1 if neg else 1))
            elif 'y' in tok:
                out_sign = -1 if tok.startswith('-') else 1
        bit_parsed.append((in_lits, out_sign))
    parsed_sbox.append(bit_parsed)

def mul2_lits(a):
    return [
        [a[7]],
        [a[0], a[7]],
        [a[1]],
        [a[2], a[7]],
        [a[3], a[7]],
        [a[4]],
        [a[5]],
        [a[6]]
    ]

def mul3_lits(a):
    return [
        [a[7], a[0]],
        [a[0], a[7], a[1]],
        [a[1], a[2]],
        [a[2], a[7], a[3]],
        [a[3], a[7], a[4]],
        [a[4], a[5]],
        [a[5], a[6]],
        [a[6], a[7]]
    ]

class AESDifferentialSAT:
    def __init__(self, solver):
        self.solver = solver
        self.next_var = 1

    def alloc_var(self):
        v = self.next_var
        self.next_var += 1
        return v

    def alloc_byte(self):
        return [self.alloc_var() for _ in range(8)]

    def alloc_state(self):
        return [self.alloc_byte() for _ in range(16)]

    def add_sbox(self, in_byte, out_byte):
        for bit_idx in range(8):
            out_v = out_byte[bit_idx]
            for in_lits, out_sign in parsed_sbox[bit_idx]:
                cl = [sign * in_byte[idx] for idx, sign in in_lits] + [out_sign * out_v]
                self.solver.add_clause(cl)

    def sub_bytes(self, in_state):
        out_state = self.alloc_state()
        for i in range(16):
            self.add_sbox(in_state[i], out_state[i])
        return out_state

    def shift_rows(self, state):
        return [
            state[0], state[5], state[10], state[15],
            state[4], state[9], state[14], state[3],
            state[8], state[13], state[2], state[7],
            state[12], state[1], state[6], state[11]
        ]

    def mix_columns(self, state):
        out_state = self.alloc_state()
        for c in range(4):
            a_col = state[4*c : 4*c+4]
            b_col = out_state[4*c : 4*c+4]
            m2 = [mul2_lits(a_col[i]) for i in range(4)]
            m3 = [mul3_lits(a_col[i]) for i in range(4)]
            for k in range(8):
                self.solver.add_xor_clause(m2[0][k] + m3[1][k] + [a_col[2][k], a_col[3][k], b_col[0][k]], False)
                self.solver.add_xor_clause([a_col[0][k]] + m2[1][k] + m3[2][k] + [a_col[3][k], b_col[1][k]], False)
                self.solver.add_xor_clause([a_col[0][k], a_col[1][k]] + m2[2][k] + m3[3][k] + [b_col[2][k]], False)
                self.solver.add_xor_clause(m3[0][k] + [a_col[1][k], a_col[2][k]] + m2[3][k] + [b_col[3][k]], False)
        return out_state

    def add_round_key(self, state, rkey):
        out_state = self.alloc_state()
        for i in range(16):
            for k in range(8):
                self.solver.add_xor_clause([state[i][k], rkey[i][k], out_state[i][k]], False)
        return out_state

    def assert_round10_output(self, z10_state, k10, c_bytes):
        for i in range(16):
            val = c_bytes[i]
            for k in range(8):
                bit = (val >> k) & 1
                self.solver.add_xor_clause([z10_state[i][k], k10[i][k]], bool(bit))

    def prev_round_key(self, rk, r):
        w = [rk[4*i : 4*i+4] for i in range(4)]
        prev_w = [None] * 4
        prev_w[3] = [self.alloc_byte() for _ in range(4)]
        for i in range(4):
            for k in range(8):
                self.solver.add_xor_clause([w[3][i][k], w[2][i][k], prev_w[3][i][k]], False)
        prev_w[2] = [self.alloc_byte() for _ in range(4)]
        for i in range(4):
            for k in range(8):
                self.solver.add_xor_clause([w[2][i][k], w[1][i][k], prev_w[2][i][k]], False)
        prev_w[1] = [self.alloc_byte() for _ in range(4)]
        for i in range(4):
            for k in range(8):
                self.solver.add_xor_clause([w[1][i][k], w[0][i][k], prev_w[1][i][k]], False)
        rot = prev_w[3][1:] + prev_w[3][:1]
        sub = [self.alloc_byte() for _ in range(4)]
        for i in range(4):
            self.add_sbox(rot[i], sub[i])
        RCON = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]
        rcon_val = RCON[r]
        prev_w[0] = [self.alloc_byte() for _ in range(4)]
        for i in range(4):
            rc_byte = rcon_val if i == 0 else 0
            for k in range(8):
                rc_bit = (rc_byte >> k) & 1
                self.solver.add_xor_clause([w[0][i][k], sub[i][k], prev_w[0][i][k]], bool(rc_bit))
        res = []
        for c in range(4):
            res.extend(prev_w[c])
        return res

def test_sim():
    print("[*] Generating test key and Round 7 fault...")
    import random
    sim_key = bytes([random.randint(0, 255) for _ in range(16)])
    rks = key_expansion(sim_key)
    true_k10 = bytes(rks[10])

    p0 = b'TestPlaintext000'
    FAULT_COL = 1
    FAULT_ROW = 2
    # In round 7 before MC (after SR):
    # State column-major: byte index is 4*col + row
    FAULT_BYTE = 4 * FAULT_COL + FAULT_ROW
    FAULT_VAL = 0x42

    nom0 = aes_encrypt(p0, rks)
    flt0 = aes_encrypt(p0, rks, {'round': 7, 'point': 'after_sr', 'byte_idx': FAULT_BYTE, 'value': FAULT_VAL})

    print(f"[*] True K10: {true_k10.hex()}")
    print(f"[*] Nom0:     {nom0.hex()}")
    print(f"[*] Flt0:     {flt0.hex()}")

    solver = pycryptosat.Solver()
    sat_builder = AESDifferentialSAT(solver)

    # Allocate K10
    k10 = sat_builder.alloc_state()
    k9 = sat_builder.prev_round_key(k10, 10)
    k8 = sat_builder.prev_round_key(k9, 9)

    # Encode nominal path from Round 8
    x8_nom = sat_builder.alloc_state()
    y8_nom = sat_builder.sub_bytes(x8_nom)
    z8_nom = sat_builder.shift_rows(y8_nom)
    w8_nom = sat_builder.mix_columns(z8_nom)
    x9_nom = sat_builder.add_round_key(w8_nom, k8)
    y9_nom = sat_builder.sub_bytes(x9_nom)
    z9_nom = sat_builder.shift_rows(y9_nom)
    w9_nom = sat_builder.mix_columns(z9_nom)
    x10_nom = sat_builder.add_round_key(w9_nom, k9)
    y10_nom = sat_builder.sub_bytes(x10_nom)
    z10_nom = sat_builder.shift_rows(y10_nom)
    sat_builder.assert_round10_output(z10_nom, k10, nom0)

    # Encode faulty path from Round 8
    x8_flt = sat_builder.alloc_state()
    # 3 columns are identical
    for c in range(4):
        if c != FAULT_COL:
            for u in range(4):
                for k in range(8):
                    solver.add_xor_clause([x8_flt[4*c + u][k], x8_nom[4*c + u][k]], False)

    # Active column FAULT_COL is MC(delta at FAULT_ROW)
    MC = [
        [2, 3, 1, 1],
        [1, 2, 3, 1],
        [1, 1, 2, 3],
        [3, 1, 1, 2]
    ]
    delta = sat_builder.alloc_byte()
    solver.add_clause(delta) # delta != 0
    m2_d = mul2_lits(delta)
    m3_d = mul3_lits(delta)
    for u in range(4):
        coef = MC[u][FAULT_ROW]
        for k in range(8):
            if coef == 1:
                diff_lits = [delta[k]]
            elif coef == 2:
                diff_lits = m2_d[k]
            elif coef == 3:
                diff_lits = m3_d[k]
            solver.add_xor_clause(diff_lits + [x8_flt[4*FAULT_COL + u][k], x8_nom[4*FAULT_COL + u][k]], False)

    y8_flt = sat_builder.sub_bytes(x8_flt)
    z8_flt = sat_builder.shift_rows(y8_flt)
    w8_flt = sat_builder.mix_columns(z8_flt)
    x9_flt = sat_builder.add_round_key(w8_flt, k8)
    y9_flt = sat_builder.sub_bytes(x9_flt)
    z9_flt = sat_builder.shift_rows(y9_flt)
    w9_flt = sat_builder.mix_columns(z9_flt)
    x10_flt = sat_builder.add_round_key(w9_flt, k9)
    y10_flt = sat_builder.sub_bytes(x10_flt)
    z10_flt = sat_builder.shift_rows(y10_flt)
    sat_builder.assert_round10_output(z10_flt, k10, flt0)

    print(f"[*] SAT problem built. Total vars: {sat_builder.next_var - 1}. Solving...")
    t0 = time.time()
    sat, sol = solver.solve()
    elapsed = time.time() - t0
    print(f"[*] Solved in {elapsed:.2f}s. SAT: {sat}")
    if sat:
        k10_recovered = []
        for i in range(16):
            byte_val = sum((1 << k) for k in range(8) if sol[k10[i][k]])
            k10_recovered.append(byte_val)
        k10_rec_bytes = bytes(k10_recovered)
        print(f"[*] Recovered K10: {k10_rec_bytes.hex()}")
        print(f"[*] Match true K10? {k10_rec_bytes == true_k10}")

if __name__ == '__main__':
    test_sim()
