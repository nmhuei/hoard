import z3, time
import phoenixAES
from test_fault_harness import key_expansion, aes_encrypt
import script.test_fault_harness as tfh
tfh.SBOX = list(phoenixAES._AesSBox)

def z3_xtime(b):
    return z3.If((b & 0x80) != 0, (b << 1) ^ 0x1B, b << 1)

def z3_mul(c, byte):
    x = z3_xtime(byte)
    x2 = z3_xtime(x)
    x3 = z3_xtime(x2)
    if c == 0x0e: return x ^ x2 ^ x3
    if c == 0x0b: return byte ^ x ^ x3
    if c == 0x0d: return byte ^ x2 ^ x3
    if c == 0x09: return byte ^ x3
    return z3.BitVecVal(0, 8)

def z3_inv_mix_columns(state):
    res = []
    for c in range(4):
        col = state[4*c : 4*c+4]
        c0 = z3_mul(0x0e, col[0]) ^ z3_mul(0x0b, col[1]) ^ z3_mul(0x0d, col[2]) ^ z3_mul(0x09, col[3])
        c1 = z3_mul(0x09, col[0]) ^ z3_mul(0x0e, col[1]) ^ z3_mul(0x0b, col[2]) ^ z3_mul(0x0d, col[3])
        c2 = z3_mul(0x0d, col[0]) ^ z3_mul(0x09, col[1]) ^ z3_mul(0x0e, col[2]) ^ z3_mul(0x0b, col[3])
        c3 = z3_mul(0x0b, col[0]) ^ z3_mul(0x0d, col[1]) ^ z3_mul(0x09, col[2]) ^ z3_mul(0x0e, col[3])
        res.extend([c0, c1, c2, c3])
    return res

def z3_inv_shift_rows(state):
    return [
        state[0], state[13], state[10], state[7],
        state[4], state[1], state[14], state[11],
        state[8], state[5], state[2], state[15],
        state[12], state[9], state[6], state[3]
    ]

# Setup S-box function
sb_func = z3.Function('sbox', z3.BitVecSort(8), z3.BitVecSort(8))
inv_sb_func = z3.Function('inv_sbox', z3.BitVecSort(8), z3.BitVecSort(8))

solver = z3.Solver()
for i in range(256):
    solver.add(sb_func(z3.BitVecVal(i, 8)) == z3.BitVecVal(phoenixAES._AesSBox[i], 8))
    inv_val = phoenixAES._AesSBox.index(i)
    solver.add(inv_sb_func(z3.BitVecVal(i, 8)) == z3.BitVecVal(inv_val, 8))

def z3_inv_sub_bytes(state):
    return [inv_sb_func(b) for b in state]

RCON = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]
def z3_prev_round_key(rk, round_idx):
    w = [rk[4*c : 4*c+4] for c in range(4)]
    prev_w = [None] * 4
    prev_w[3] = [a ^ b for a, b in zip(w[3], w[2])]
    prev_w[2] = [a ^ b for a, b in zip(w[2], w[1])]
    prev_w[1] = [a ^ b for a, b in zip(w[1], w[0])]
    temp = prev_w[3][1:] + prev_w[3][:1]
    temp = [sb_func(b) for b in temp]
    temp[0] ^= RCON[round_idx]
    prev_w[0] = [a ^ b for a, b in zip(w[0], temp)]
    res = []
    for c in range(4):
        res.extend(prev_w[c])
    return res

print("[+] Z3 AES operations compiled successfully.")

def z3_rewind_to_r7(c_bytes, k10, k9, k8, k7):
    # Round 10
    c_vec = [z3.BitVecVal(b, 8) for b in c_bytes]
    a = [cv ^ kv for cv, kv in zip(c_vec, k10)]
    b = z3_inv_shift_rows(a)
    x = z3_inv_sub_bytes(b)
    
    # Round 9
    c = [xv ^ kv for xv, kv in zip(x, k9)]
    d = z3_inv_mix_columns(c)
    e = z3_inv_shift_rows(d)
    y = z3_inv_sub_bytes(e)
    
    # Round 8
    f = [yv ^ kv for yv, kv in zip(y, k8)]
    g = z3_inv_mix_columns(f)
    h = z3_inv_shift_rows(g)
    u = z3_inv_sub_bytes(h)
    
    # Round 7 after SR:
    i = [uv ^ kv for uv, kv in zip(u, k7)]
    t = z3_inv_mix_columns(i)
    return t

# Create simulated Round 7 fault
sim_key = bytes(range(16))
rks = key_expansion(sim_key)
p0 = b'TestPlaintext000'
p1 = b'TestPlaintext111'

FAULT_BYTE = 5
nom0 = aes_encrypt(p0, rks)
flt0 = aes_encrypt(p0, rks, {'round': 7, 'point': 'after_sr', 'byte_idx': FAULT_BYTE, 'value': 0x42})

nom1 = aes_encrypt(p1, rks)
flt1 = aes_encrypt(p1, rks, {'round': 7, 'point': 'after_sr', 'byte_idx': FAULT_BYTE, 'value': 0x42})

print('[*] Setting up Z3 variables for K10...')
k10_sym = [z3.BitVec(f'k10_{i}', 8) for i in range(16)]
k9_sym = z3_prev_round_key(k10_sym, 10)
k8_sym = z3_prev_round_key(k9_sym, 9)
k7_sym = z3_prev_round_key(k8_sym, 8)

t0_nom = z3_rewind_to_r7(nom0, k10_sym, k9_sym, k8_sym, k7_sym)
t0_flt = z3_rewind_to_r7(flt0, k10_sym, k9_sym, k8_sym, k7_sym)

# Constrain 15 bytes to 0 on sample 0
for b in range(16):
    if b != FAULT_BYTE:
        solver.add((t0_nom[b] ^ t0_flt[b]) == 0)

solver.add((t0_nom[FAULT_BYTE] ^ t0_flt[FAULT_BYTE]) != 0)

print('[*] Solving with Z3 on 1 sample...')
t_start = time.time()
res = solver.check()
elapsed = time.time() - t_start
print(f'[*] Result: {res} in {elapsed:.2f}s')
if res == z3.sat:
    m = solver.model()
    k10_found = [m[k10_sym[i]].as_long() for i in range(16)]
    print('Found K10:', bytes(k10_found).hex())
    print('Actual K10:', bytes(rks[10]).hex())
    print('Match?', bytes(k10_found) == bytes(rks[10]))
