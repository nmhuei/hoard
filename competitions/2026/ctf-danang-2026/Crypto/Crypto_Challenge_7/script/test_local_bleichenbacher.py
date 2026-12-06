import random
from Crypto.PublicKey import RSA

def cdiv(a, b):
    return -((-a) // b)

def fdiv(a, b):
    return a // b

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for cur_a, cur_b in intervals[1:]:
        prev_a, prev_b = merged[-1]
        if cur_a <= prev_b:
            merged[-1] = (prev_a, max(prev_b, cur_b))
        else:
            merged.append((cur_a, cur_b))
    return merged

def run_local_test():
    # 256-bit key for super fast verification of the entire loop
    import sympy
    p = sympy.randprime(2**127, 2**128)
    q = sympy.randprime(2**127, 2**128)
    n = p * q
    e = 65537
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    k = (n.bit_length() + 7) // 8
    B = 2**(8*(k - 2))

    # Construct conformant test message
    secret = b"LOCAL_TEST_SECRET"
    ps_len = k - 3 - len(secret)
    raw = b"\x00\x02" + b"\xff" * ps_len + b"\x00" + secret
    assert len(raw) == k
    m_real = int.from_bytes(raw, "big")
    assert 2*B <= m_real < 3*B

    c_target = pow(m_real, e, n)

    query_count = 0
    def oracle(c_val):
        nonlocal query_count
        query_count += 1
        dec = pow(c_val, d, n)
        # Check if 2B <= dec < 3B
        return (2*B <= dec < 3*B)

    print(f"[*] Starting Bleichenbacher test on {k*8}-bit RSA...")
    print(f"[*] Oracle(c_target) = {oracle(c_target)} (queries: {query_count})")

    # Step 1: Blinding (c_target is already conformant)
    c0 = c_target
    M = [(2*B, 3*B - 1)]
    s = 1
    i = 1

    while True:
        # Step 2: Search for next s_i
        if i == 1:
            # Step 2.a: Starting search
            # We iterate over r >= 1 and check valid s ranges
            found = False
            r = 1
            while not found:
                s_min = cdiv(2*B + r*n, 3*B - 1)
                s_max = fdiv(3*B - 1 + r*n, 2*B)
                for cand_s in range(s_min, s_max + 1):
                    c_probe = (c0 * pow(cand_s, e, n)) % n
                    if oracle(c_probe):
                        s = cand_s
                        found = True
                        break
                r += 1
        elif len(M) > 1:
            # Step 2.b: Searching with more than one interval
            found = False
            cand_s = s + 1
            while not found:
                c_probe = (c0 * pow(cand_s, e, n)) % n
                if oracle(c_probe):
                    s = cand_s
                    found = True
                    break
                cand_s += 1
        else:
            # Step 2.c: Searching with one interval left
            a, b = M[0]
            found = False
            r = cdiv(2 * (b * s - 2*B), n)
            while not found:
                s_min = cdiv(2*B + r*n, b)
                s_max = fdiv(3*B - 1 + r*n, a)
                for cand_s in range(s_min, s_max + 1):
                    c_probe = (c0 * pow(cand_s, e, n)) % n
                    if oracle(c_probe):
                        s = cand_s
                        found = True
                        break
                if not found:
                    r += 1

        # Step 3: Narrowing set of intervals
        new_M = []
        for a, b in M:
            r_min = cdiv(a * s - 3*B + 1, n)
            r_max = fdiv(b * s - 2*B, n)
            for r_val in range(r_min, r_max + 1):
                new_a = max(a, cdiv(2*B + r_val*n, s))
                new_b = min(b, fdiv(3*B - 1 + r_val*n, s))
                if new_a <= new_b:
                    new_M.append((new_a, new_b))

        M = merge_intervals(new_M)
        print(f"[i={i}] Found s={s}, intervals={len(M)}, width={M[0][1]-M[0][0] if len(M)==1 else 'N/A'}, total queries={query_count}")

        # Step 4: Computing solution
        if len(M) == 1 and M[0][0] == M[0][1]:
            recovered_m = M[0][0]
            print(f"[+] Recovered m successfully in {query_count} queries!")
            assert recovered_m == m_real, "Recovered m does not match!"
            rec_bytes = recovered_m.to_bytes(k, "big")
            print(f"[+] Decrypted bytes: {rec_bytes}")
            return True

        i += 1

if __name__ == "__main__":
    run_local_test()
