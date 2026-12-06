#!/usr/bin/env python3
"""
Look for graph/certificate structure across rows.

Prior ciphertext-factor work scanned each row's factorization as local numeric
features. This script checks cross-row relations: ciphertext prime factors that
collide with modulus primes, with neighboring primes, or induce row graphs whose
component/order structure might encode text.
"""
import json
import re
from collections import defaultdict, deque
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOG_CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"
CFACT = ROOT / "solve" / "attempt-codex-07" / "ciphertext_factorization_records.json"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")


def scan(label, blob, hits):
    m = FLAG_RE.search(blob)
    if m:
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0:
        hits.append((label + ":loose", blob[pos:pos + 120]))


def pack_order(order):
    return bytes(i & 0xff for i in order)


def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for j, b in enumerate(bits[i:i + 8]):
            v |= (b & 1) << (7 - j)
        out.append(v)
    return bytes(out)


def preview(blob, limit=100):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob[:limit])


def main():
    rows = json.loads(LOG_CACHE.read_text())
    cfacts = {rec["idx"]: rec for rec in json.loads(CFACT.read_text())}
    modulus_prime_owner = {}
    for r in rows:
        modulus_prime_owner[r["p"]] = (r["idx"], "p")
        modulus_prime_owner[r["q"]] = (r["idx"], "q")

    exact_edges = []
    near_edges = []
    small_shared = defaultdict(list)
    for r in rows:
        rec = cfacts[r["idx"]]
        for sp, exp in rec["factor_json"].items():
            f = int(sp)
            if f in modulus_prime_owner:
                exact_edges.append((r["idx"], f, modulus_prime_owner[f], exp))
            for delta in (-2, -1, 1, 2):
                if f + delta in modulus_prime_owner:
                    near_edges.append((r["idx"], f, delta, modulus_prime_owner[f + delta], exp))
            if f < 100000:
                small_shared[f].append(r["idx"])

    repeated_small = {f: ids for f, ids in small_shared.items() if len(ids) >= 3}

    def build_graph(min_factor):
        factor_to_rows = defaultdict(list)
        for idx, rec in cfacts.items():
            for sp in rec["factor_json"]:
                f = int(sp)
                if f >= min_factor:
                    factor_to_rows[f].append(idx)
        adj = defaultdict(set)
        for f, ids in factor_to_rows.items():
            if len(ids) < 2:
                continue
            for a in ids:
                for b in ids:
                    if a != b:
                        adj[a].add(b)
        seen = set()
        components = []
        for r in rows:
            idx = r["idx"]
            if idx in seen:
                continue
            q = deque([idx])
            seen.add(idx)
            comp = []
            while q:
                u = q.popleft()
                comp.append(u)
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        q.append(v)
            components.append(sorted(comp))
        components.sort(key=lambda c: (-len(c), c[0]))
        return adj, components

    adj, components = build_graph(1)
    graph_variants = {
        "all": (adj, components),
        "ge_101": build_graph(101),
        "ge_1009": build_graph(1009),
        "ge_1000003": build_graph(1000003),
    }

    hits = []
    print("XGRAPH10_ROWS", len(rows))
    print("XGRAPH10_EXACT_MOD_FACTOR_EDGES", len(exact_edges))
    print("XGRAPH10_NEAR_MOD_FACTOR_EDGES", len(near_edges))
    print("XGRAPH10_REPEATED_SMALL_FACTORS", len(repeated_small))
    print("XGRAPH10_COMPONENTS", len(components), "largest", [len(c) for c in components[:12]])
    for name, (g_adj, g_components) in graph_variants.items():
        print("XGRAPH10_GRAPHVAR", name, "components", len(g_components), "largest", [len(c) for c in g_components[:12]], "edges2", sum(len(v) for v in g_adj.values()) // 2)
    for item in exact_edges[:40]:
        print("XGRAPH10_EXACT", item)
    for item in near_edges[:40]:
        print("XGRAPH10_NEAR", item)
    for f, ids in sorted(repeated_small.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:40]:
        print("XGRAPH10_SMALL", f, len(ids), ids[:30])

    streams = {
        "has_factor2_bits": bits_to_bytes([1 if 2 in map(int, cfacts[i]["factor_json"].keys()) else 0 for i in range(len(rows))]),
        "has_factor3_bits": bits_to_bytes([1 if 3 in map(int, cfacts[i]["factor_json"].keys()) else 0 for i in range(len(rows))]),
    }
    for name, (g_adj, g_components) in graph_variants.items():
        degree_order = sorted(range(len(rows)), key=lambda i: (len(g_adj[i]), i), reverse=True)
        comp_sizes_by_idx = [0] * len(rows)
        for comp in g_components:
            for idx in comp:
                comp_sizes_by_idx[idx] = len(comp)
        streams[f"{name}_degree_file"] = bytes(len(g_adj[i]) & 0xff for i in range(len(rows)))
        streams[f"{name}_degree_order_idx_low"] = pack_order(degree_order)
        streams[f"{name}_component_size_file"] = bytes(x & 0xff for x in comp_sizes_by_idx)
        streams[f"{name}_has_shared_factor_bits"] = bits_to_bytes([1 if g_adj[i] else 0 for i in range(len(rows))])
        streams[f"{name}_omega_by_degree"] = bytes(cfacts[i]["omega"] & 0xff for i in degree_order)
        streams[f"{name}_Omega_by_degree"] = bytes(cfacts[i]["Omega"] & 0xff for i in degree_order)
    for label, blob in streams.items():
        scan(label, blob, hits)
    print("XGRAPH10_HITS", len(hits))
    for label, hit in hits:
        print("XGRAPH10_HIT", label, repr(hit[:140]))
    print("XGRAPH10_PREVIEWS")
    for label, blob in streams.items():
        print("XGRAPH10_PREVIEW", label, preview(blob))


if __name__ == "__main__":
    main()
