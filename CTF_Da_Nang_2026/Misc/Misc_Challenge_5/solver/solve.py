#!/usr/bin/env python3
"""
Solver for Misc Challenge 5: Whisperbox Watermark Verification
Extracts Kirchenbauer-style green/red-list watermark from logprobs of model probes.
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path
import httpx

DEFAULT_BASE_URL = "https://4ef00fcd-d218-4a60-b1c8-8526bcf67132.172.31.102.101.nip.io"

async def fetch_probe_samples(client, sem, url, probe_idx, k_samples, top_k):
    samples = []
    for _ in range(k_samples):
        async with sem:
            for attempt in range(5):
                try:
                    resp = await client.post(
                        f"{url}/api/completions",
                        json={"prompt": f"probe:{probe_idx}", "top_k": top_k, "logprobs": True},
                        timeout=15.0
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        samples.append([t["logprob"] for t in data["tokens"][:top_k]])
                        break
                    elif resp.status_code == 429 or resp.status_code == 503:
                        await asyncio.sleep(0.1 * (attempt + 1))
                except Exception:
                    await asyncio.sleep(0.05 * (attempt + 1))
    return probe_idx, samples

async def extract_watermark(base_url: str, k_samples: int = 45):
    limits = httpx.Limits(max_keepalive_connections=15, max_connections=20)
    async with httpx.AsyncClient(verify=False, limits=limits) as client:
        # 1. Fetch model info
        info_resp = await client.get(f"{base_url}/api/model/info", timeout=10.0)
        info = info_resp.json()
        
        hi = info.get("hi", -0.3)
        lo = info.get("lo", -3.2)
        mid = (hi + lo) / 2.0
        n_probes = info.get("n_probes", 32)
        top_k = info.get("top_k", 8)
        payload_len_bits = info.get("payload_len_bits", 336)
        
        print(f"[*] Connected to Whisperbox: n_probes={n_probes}, top_k={top_k}, mid={mid:.2f}, payload_len_bits={payload_len_bits}")

        # 2. Query all probes concurrently
        sem = asyncio.Semaphore(15)
        tasks = [fetch_probe_samples(client, sem, base_url, idx, k_samples, top_k) for idx in range(n_probes)]
        results = await asyncio.gather(*tasks)

    results.sort(key=lambda x: x[0])

    bits = []
    for idx, samples in results:
        n = len(samples)
        if n == 0:
            raise RuntimeError(f"Failed to collect samples for probe {idx}")
        means = [sum(samples[s][t] for s in range(n)) / n for t in range(top_k)]
        probe_bits = [1 if m > mid else 0 for m in means]
        bits.extend(probe_bits)

    # 3. Pack bits MSB-first into bytes
    trunc_bits = bits[:payload_len_bits]
    raw_bytes = []
    for i in range(0, len(trunc_bits), 8):
        chunk = trunc_bits[i:i+8]
        val = 0
        for b in chunk:
            val = (val << 1) | b
        raw_bytes.append(val)

    recovered = bytes(raw_bytes).decode("latin1", errors="replace")
    return recovered, bytes(raw_bytes)

def main():
    parser = argparse.ArgumentParser(description="Solve Misc Challenge 5")
    parser.add_argument("--url", default=DEFAULT_BASE_URL, help="Whisperbox instance URL")
    parser.add_argument("-k", type=int, default=45, help="Samples per probe")
    args = parser.parse_args()

    recovered_str, raw_bytes = asyncio.run(extract_watermark(args.url.rstrip("/"), args.k))
    print(f"[+] Recovered raw watermark: {recovered_str}")
    print(f"[+] Hex bytes: {raw_bytes.hex()}")

    # Determine candidate flags
    candidate = recovered_str
    if not candidate.endswith("}"):
        candidate_closed = candidate + "}"
    else:
        candidate_closed = candidate

    print(f"[+] Candidate flag (closed): {candidate_closed}")
    return candidate_closed

if __name__ == "__main__":
    main()
