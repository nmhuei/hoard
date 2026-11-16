import asyncio
import httpx
import json

URL = "https://4ef00fcd-d218-4a60-b1c8-8526bcf67132.172.31.102.101.nip.io/api/completions"
HI = -0.3
LO = -3.2
MID = (HI + LO) / 2  # -1.75
K_SAMPLES = 50
N_PROBES = 32

async def fetch_probe_samples(client, sem, idx, k):
    samples = []
    for _ in range(k):
        async with sem:
            for attempt in range(5):
                try:
                    resp = await client.post(
                        URL,
                        json={"prompt": f"probe:{idx}", "top_k": 8, "logprobs": True},
                        timeout=10.0
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        samples.append([t["logprob"] for t in data["tokens"]])
                        break
                    elif resp.status_code == 429:
                        await asyncio.sleep(0.1)
                except Exception as e:
                    await asyncio.sleep(0.05)
    return idx, samples

async def main():
    limits = httpx.Limits(max_keepalive_connections=20, max_connections=25)
    async with httpx.AsyncClient(verify=False, limits=limits) as client:
        sem = asyncio.Semaphore(20)
        tasks = [fetch_probe_samples(client, sem, idx, K_SAMPLES) for idx in range(N_PROBES)]
        results = await asyncio.gather(*tasks)
    
    results.sort(key=lambda x: x[0])
    
    recovered_bytes = []
    all_bits = []
    for idx, samples in results:
        # compute mean for each of the 8 tokens
        n = len(samples)
        means = [sum(samples[s][t] for s in range(n)) / n for t in range(8)]
        bits = [1 if m > MID else 0 for m in means]
        all_bits.extend(bits)
        val = 0
        for b in bits:
            val = (val << 1) | b
        recovered_bytes.append(val)
        ch = chr(val) if 32 <= val <= 126 else f"\\x{val:02x}"
        print(f"probe {idx:02d}: char={ch} byte=0x{val:02x} bits={''.join(map(str, bits))} means={[round(m, 2) for m in means]}")
    
    text = bytes(recovered_bytes).decode('latin1', errors='replace')
    print("\nRecovered 32 bytes:")
    print(text)
    print("Hex:", bytes(recovered_bytes).hex())

if __name__ == "__main__":
    asyncio.run(main())
