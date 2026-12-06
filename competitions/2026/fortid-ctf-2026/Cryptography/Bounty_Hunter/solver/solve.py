#!/usr/bin/env python3
"""
Bounty Hunter Exploit / Solver
Vulnerability: Soundness flaw in TwinFold-PCS-v2 polynomial commitment folding.
The verifier does not check intermediate folding polynomial degree or cross-round consistency.
Any degree-1 polynomial can be injected to zero out intermediate evaluations and force
an arbitrary claimed evaluation at the final round.
"""

import argparse
import hashlib
import json
import socket
import sys
import urllib.parse
import urllib.request

P = 35182531786822156541290684230036086178800502148536840364113258180206318266211


def F(x):
    return int(x) % P


def inv(x):
    return pow(F(x), P - 2, P)


def h_int(*parts):
    h = hashlib.sha256()
    for part in parts:
        b = part if isinstance(part, bytes) else str(part).encode()
        h.update(len(b).to_bytes(4, "big"))
        h.update(b)
    return int.from_bytes(h.digest(), "big") % P


def bits_le(x, n):
    return [(int(x) >> i) & 1 for i in range(n)]


def point_bits(report_id, field, manifest):
    enc = manifest["encoding"]
    col = enc["columns"][field]
    return bits_le(report_id, enc["report_id_bits"]) + bits_le(col, enc["column_bits"])


def challenge(snapshot_id, commitment, report_id, field, claimed_value):
    r = h_int("TwinFold-v2", snapshot_id, commitment, report_id, field, claimed_value)
    return 7 if r in (0, 1, P - 1) else r


def ladder(rho, n):
    xs = []
    x = F(rho)
    for _ in range(n + 1):
        xs.append(x)
        x = x * x % P
    return xs


def eval_poly(coeffs, x):
    y = 0
    x = F(x)
    for c in reversed(coeffs):
        y = (y * x + F(c)) % P
    return y


def commit(coeffs):
    h = hashlib.sha256()
    h.update(b"TwinFold coefficient commitment")
    h.update(len(coeffs).to_bytes(4, "big"))
    for c in coeffs:
        h.update(F(c).to_bytes(32, "big"))
    return h.hexdigest()


def fold_value(a, b, bit, x):
    a = F(a)
    b = F(b)
    x = F(x)
    if bit == 0:
        return (a + b) * inv(2) % P
    return (a - b) * inv(2 * x) % P


def http_get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "curl/7.88.1"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def forge_proof(manifest, vector, report_id, field, claimed_value):
    claimed = F(claimed_value)
    bits = point_bits(report_id, field, manifest)
    n = len(bits)
    rho = challenge(manifest["snapshot_id"], manifest["commitment"], report_id, field, claimed)
    xs = ladder(rho, n)

    rounds = []
    fold_commitments = []

    # Round 0: Evaluate genuine vector, steer next value to 0
    coeffs_0 = vector
    a_0 = eval_poly(coeffs_0, xs[0])
    b_0 = eval_poly(coeffs_0, -xs[0])
    v_1 = fold_value(a_0, b_0, bits[0], xs[0])

    if bits[1] == 0:
        c0 = 0
        c1 = v_1 * inv(xs[1]) % P
    else:
        c1 = 0
        c0 = v_1

    next_coeffs_0 = [c0, c1]
    rounds.append({
        "a": str(a_0),
        "b": str(b_0),
        "next_coeffs": [str(c0), str(c1)],
    })
    fold_commitments.append(commit(next_coeffs_0))

    # Round 1: Evaluate c0 + c1*X, folding produces 0
    coeffs_1 = next_coeffs_0
    a_1 = eval_poly(coeffs_1, xs[1])
    b_1 = eval_poly(coeffs_1, -xs[1])
    next_coeffs_1 = [0, 0]
    rounds.append({
        "a": str(a_1),
        "b": str(b_1),
        "next_coeffs": ["0", "0"],
    })
    fold_commitments.append(commit(next_coeffs_1))

    # Rounds 2 to n - 3: Maintain zero state
    for _ in range(2, n - 2):
        rounds.append({
            "a": "0",
            "b": "0",
            "next_coeffs": ["0", "0"],
        })
        fold_commitments.append(commit([0, 0]))

    # Round n - 2: Steer from 0 to target claimed value
    if bits[n - 1] == 0:
        k0 = claimed
        k1 = (-claimed * inv(xs[n - 1])) % P
    else:
        k1 = claimed
        k0 = (-claimed * xs[n - 1]) % P

    next_coeffs_n2 = [k0, k1]
    rounds.append({
        "a": "0",
        "b": "0",
        "next_coeffs": [str(k0), str(k1)],
    })
    fold_commitments.append(commit(next_coeffs_n2))

    # Round n - 1: Final fold yields claimed value
    coeffs_last = next_coeffs_n2
    a_last = eval_poly(coeffs_last, xs[n - 1])
    b_last = eval_poly(coeffs_last, -xs[n - 1])
    next_coeffs_last = [claimed]
    rounds.append({
        "a": str(a_last),
        "b": str(b_last),
        "next_coeffs": [str(claimed)],
    })
    fold_commitments.append(commit(next_coeffs_last))

    return {
        "claimed_value": str(claimed_value),
        "field": field,
        "fold_commitments": fold_commitments,
        "report_id": report_id,
        "rounds": rounds,
        "scheme": manifest["scheme"],
        "snapshot_id": manifest["snapshot_id"],
    }


def main():
    # Force IPv4 socket resolution
    orig_getaddrinfo = socket.getaddrinfo

    def ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
        return orig_getaddrinfo(host, port, socket.AF_INET, type, proto, flags)

    socket.getaddrinfo = ipv4_getaddrinfo

    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="https://bounty-hunter-835303e960b4.inst3.ctf.fortid.com")
    args = ap.parse_args()

    base = args.url.rstrip("/")
    print(f"[*] Fetching manifest and reports from {base}...")
    manifest = http_get_json(f"{base}/api/transparency/snapshots/latest/manifest.json")
    reports = http_get_json(f"{base}/api/reports.json")

    print("[*] Fetching transparency shards...")
    vector = []
    for shard in manifest["shards"]:
        shard_data = http_get_json(f"{base}{shard['path']}")
        vector += [F(x) for x in shard_data["values"]]
    print(f"[+] Loaded vector of length {len(vector)}")

    policy = reports["vault_policy"]
    target_report_id = policy["owned_report_ids"][0]
    target_field = policy["field"]
    target_val = int(policy["required_claimed_value"])

    print(f"[*] Forging proof for report {target_report_id}, {target_field} = {target_val}...")
    proof = forge_proof(manifest, vector, target_report_id, target_field, target_val)

    print("[*] Submitting proof to /vault...")
    payload = urllib.parse.urlencode({"proof": json.dumps(proof)}).encode()
    req = urllib.request.Request(f"{base}/vault", data=payload, headers={"User-Agent": "curl/7.88.1"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = resp.read().decode()

    import re
    match = re.search(r"FortID\{[^}]+\}", body)
    if match:
        print(f"[+] Flag found: {match.group(0)}")
    else:
        print("[-] Flag not found in response. Response preview:")
        print(body[:500])


if __name__ == "__main__":
    main()
